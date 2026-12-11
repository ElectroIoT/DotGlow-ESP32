#include "ota.h"
#include "config.h"
#include "display.h"
#include "github_roots.h"
#include "safemode.h"
#include <WiFi.h>
#include <WiFiClientSecure.h>
#include <HTTPClient.h>
#include <HTTPUpdate.h>
#include <time.h>

// "latest" always points at the newest full release; GitHub redirects it to the asset download.
static const char* URL_BASE = "https://github.com/" GITHUB_REPO "/releases/latest/download/";

OtaState ota;

// Every connection verifies the server certificate against the roots in github_roots.h,
// so only files really served by GitHub for this repo can be installed.
static void secure(WiFiClientSecure& client) {
    client.setCACert(GITHUB_ROOTS);
    client.setTimeout(15);   // seconds
}

// Why a connection failed, in words: the TLS library's reason (certificate, memory...) and the free memory.
// "connection refused" alone says little: HTTPClient reports every failed TLS handshake that way.
static String whyFailed(WiFiClientSecure& client) {
    char reason[96] = "";
    const int err = client.lastError(reason, sizeof(reason));
    String s;
    if (err) s = String(reason) + " [" + String(err) + "]; ";
    s += "free memory " + String(ESP.getFreeHeap() / 1024) + " KB, largest block " + String(ESP.getMaxAllocHeap() / 1024) + " KB";
    return s;
}

// What the network says, for the error message: does the name resolve, does a plain TCP connection to it work, how
// strong is the WiFi. Tells a DNS or routing problem apart from a TLS one.
static String netProbe(const char* host) {
    IPAddress ip;
    uint32_t t = millis();
    const bool resolved = WiFi.hostByName(host, ip) == 1;
    String s = String(host) + " " + (resolved ? ip.toString() : String("not found")) + " (" + String(millis() - t) + " ms)";
    if (resolved) {
        WiFiClient tcp;
        t = millis();
        const bool ok = tcp.connect(ip, 443, 4000);
        s += String(", TCP ") + (ok ? "ok" : "failed") + " (" + String(millis() - t) + " ms)";
        tcp.stop();
    }
    return s + ", WiFi " + String(WiFi.RSSI()) + " dBm";
}

static bool ready() {
    if (WiFi.status() != WL_CONNECTED) {
        ota.message = "No WiFi";
        return false;
    }
    if (time(nullptr) < 1600000000) {
        ota.message = "Waiting for internet time";
        return false;
    }
    return true;
}

static void parseVersion(const String& v, int out[3]) {
    out[0] = out[1] = out[2] = 0;
    int part = 0;
    for (size_t i = 0; i < v.length() && part < 3; i++) {
        char c = v[i];
        if (c >= '0' && c <= '9') out[part] = out[part] * 10 + (c - '0');
        else if (c == '.') part++;
    }
}

bool otaNewer(const String& v) {
    int a[3], b[3];
    parseVersion(v, a);
    parseVersion(FW_VERSION, b);
    for (int i = 0; i < 3; i++)
        if (a[i] != b[i]) return a[i] > b[i];
    return false;
}

// The newest release version, read from where github.com/<repo>/releases/latest redirects to
// (".../releases/tag/v0.4.4"): one short secure connection to github.com and nothing downloaded. The old way, fetching
// version.txt, needs two more handshakes (the download is redirected to a second host with a bigger certificate
// chain), and on a busy clock a handshake sometimes fails for lack of memory ("connection refused").
// Returns "" when it did not work; `code` is then the HTTP code or error.
static String versionFromRedirect(int& code, WiFiClientSecure& client) {
    HTTPClient http;
    http.setFollowRedirects(HTTPC_DISABLE_FOLLOW_REDIRECTS);
    http.setTimeout(15000);
    if (!http.begin(client, String("https://github.com/") + GITHUB_REPO + "/releases/latest")) {
        code = HTTPC_ERROR_CONNECTION_REFUSED;
        return "";
    }
    const char* keys[] = {"Location"};
    http.collectHeaders(keys, 1);
    code = http.GET();
    String location = http.header("Location");
    http.end();
    const int at = location.indexOf("/releases/tag/");
    if (code < 300 || code > 399 || at < 0) return "";
    String v = location.substring(at + 14);
    v.trim();
    if (v.startsWith("v") || v.startsWith("V")) v.remove(0, 1);
    return v;
}

// The older way: download version.txt of the latest release. Used when the redirect gives no tag (no release yet...).
static String versionFromAsset(bool& transient) {
    WiFiClientSecure client;
    secure(client);
    HTTPClient http;
    http.setFollowRedirects(HTTPC_STRICT_FOLLOW_REDIRECTS);
    http.setTimeout(15000);
    if (!http.begin(client, String(URL_BASE) + "version.txt")) {
        ota.message = "Could not reach GitHub";
        transient = true;
        return "";
    }
    int code = http.GET();
    if (code != HTTP_CODE_OK) {
        if (code == HTTP_CODE_NOT_FOUND) {
            ota.message = "No release published yet";
        } else {
            ota.message = "Could not reach GitHub (" + HTTPClient::errorToString(code) + "): " + whyFailed(client);
            transient = true;
        }
        http.end();
        return "";
    }
    String v = http.getString();
    http.end();
    v.trim();
    if (v.startsWith("v") || v.startsWith("V")) v.remove(0, 1);
    return v;
}

// One attempt. Sets ota.message when it fails; `transient` says that trying again may help.
static String fetchVersion(bool& transient) {
    transient = false;
    int code = 0;
    {
        WiFiClientSecure client;
        secure(client);
        String v = versionFromRedirect(code, client);
        if (v.length()) return v;
        if (code < 0 || code >= 500) {   // no real answer: connection or server trouble
            ota.message = "Could not reach GitHub (" + (code < 0 ? HTTPClient::errorToString(code) : "HTTP " + String(code)) +
                          "): " + whyFailed(client);
            transient = true;
            return "";
        }
    }
    return versionFromAsset(transient);   // GitHub answered, but without a release tag
}

bool otaCheck() {
    ota.checkedAt = millis() | 1;
    if (!ready()) return false;

    // A connection that fails often works a moment later: try up to five times, for at most about 25 seconds.
    String v, firstProbe, lastFailure;
    bool transient = false;
    int attempt = 1;
    const uint32_t started = millis();
    for (; attempt <= 5; attempt++) {
        v = fetchVersion(transient);
        if (v.length() || !transient) break;
        lastFailure = ota.message;
        Serial.printf("OTA: check %d failed: %s\n", attempt, lastFailure.c_str());
        if (attempt == 1) firstProbe = netProbe("github.com");   // which layer failed, kept even if a retry works
        ota.message = "Checking GitHub (try " + String(attempt + 1) + ")";   // hide the stale error while retrying
        if (attempt == 5 || millis() - started > 25000) break;
        serviceWait(1500UL * attempt);
    }
    if (!v.length()) {
        ota.retry = transient;
        ota.message = lastFailure.length() ? lastFailure : ota.message;
        if (transient) ota.message += " | " + firstProbe;
        Serial.println("OTA: " + ota.message);
        return false;
    }
    if (v.length() > 16) {
        ota.message = "Bad version in release";
        return false;
    }
    ota.latest = v;
    ota.retry = false;
    bool newer = otaNewer(v);
    ota.message = newer ? "Version " + v + " is available" : String("Up to date");
    if (firstProbe.length()) {
        ota.message += " (took " + String(attempt) + " tries; first failure: " + firstProbe + ")";
        Serial.println("OTA: " + ota.message);
    }
    Serial.printf("Update check: latest %s, running %s\n", v.c_str(), FW_VERSION);
    return newer;
}

void otaInstall() {
    if (!ready()) return;
    Serial.println(F("Installing update from GitHub"));
    fbClear();
    drawText(1, "Update");
    fbShow();

    httpUpdate.setFollowRedirects(HTTPC_FORCE_FOLLOW_REDIRECTS);
    httpUpdate.rebootOnUpdate(false);
    httpUpdate.setLedPin(-1);
    httpUpdate.onProgress([](int done, int total) {   // progress bar across the display
        if (total <= 0) return;
        fbClear();
        int len = (int64_t)done * W / total;
        for (int x = 0; x < len; x++)
            for (int y = 2; y < 6; y++) fbSet(x, y, true);
        for (int x = 0; x < W; x++) { fbSet(x, 0, true); fbSet(x, 7, true); }
        fbShow();
    });

    // A connection that fails (typically for lack of memory) is tried again; a failed download is not.
    String why;
    for (int attempt = 1; attempt <= 4; attempt++) {
        WiFiClientSecure client;
        secure(client);
        t_httpUpdate_return r = httpUpdate.update(client, String(URL_BASE) + FIRMWARE_ASSET);
        if (r == HTTP_UPDATE_OK) {
            Serial.println(F("Update OK, restarting"));
            scrollText("Updated!");
            restart();
        }
        why = whyFailed(client);
        if (httpUpdate.getLastError() >= 0 || attempt == 4) break;
        Serial.printf("OTA: install try %d failed: %s\n", attempt, httpUpdate.getLastErrorString().c_str());
        serviceWait(2000);
    }
    ota.message = "Update failed: " + httpUpdate.getLastErrorString() + " (" + why + ")";
    ota.retry = true;
    Serial.println(ota.message);
    scrollText("Update failed");
}
