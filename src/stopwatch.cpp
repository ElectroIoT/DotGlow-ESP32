#include "stopwatch.h"
#include "config.h"
#include "countdown.h"
#include "display.h"
#include "settings.h"
#include "sound.h"

// Stopwatch, driven by the app / web API and the optional push button:
//
//   tap  -> clock showing: open the stopwatch and start; stopwatch showing: start / pause
//   hold -> running or paused with time: reset to 0;  already at 0: back to the clock
//   stopped (or opened and not started) for cfg.swExit's time: back to the clock by itself

static const uint16_t EXIT_SEC[SW_EXIT_COUNT]  = {10, 30, 60, 300, 1800, 0};   // 0 = never
static const char*    EXIT_NAME[SW_EXIT_COUNT] = {"10 s", "30 s", "1 min", "5 min", "30 min", "Never"};

const char* stopwatchExitName(int i) { return i >= 0 && i < SW_EXIT_COUNT ? EXIT_NAME[i] : ""; }

static bool     active  = false;
static bool     running = false;
static uint32_t startedAt = 0;   // millis() when it last started running
static uint32_t stored = 0;      // ms counted before that
static uint32_t idleSince = 0;

uint32_t stopwatchMs() { return stored + (running ? millis() - startedAt : 0); }

static void swStart() {
    if (running) return;
    running = true;
    startedAt = millis();
    soundCue(cfg.swSound, CUE_START);
}

static void swPause() {
    if (!running) return;
    stored = stopwatchMs();
    running = false;
    idleSince = millis();
    soundCue(cfg.swSound, CUE_PAUSE);
}

static void swReset() { running = false; stored = 0; idleSince = millis(); }

static void swOpen() {
    countdownClose();   // one of the two at a time on the display
    active = true;
    swReset();
}

static void swClose() { active = false; swReset(); }

static void swResetCued() {
    if (running || stored) soundCue(cfg.swSound, CUE_RESET);
    swReset();
}

bool stopwatchCommand(const String& action) {
    if      (action == "start")  { if (!active) swOpen(); swStart(); }
    else if (action == "pause")  swPause();
    else if (action == "toggle") { if (!active) { swOpen(); swStart(); } else if (running) swPause(); else swStart(); }
    else if (action == "reset")  { if (!active) swOpen(); swResetCued(); }
    else if (action == "open")   { if (!active) swOpen(); }
    else if (action == "exit")   swClose();
    else return false;
    return true;
}

void stopwatchButton(bool hold) {
    if (!hold || !active) stopwatchCommand("toggle");
    else if (running || stored) swResetCued();
    else swClose();
}

String stopwatchJson() {
    return String("{\"on\":") + (active ? "true" : "false") + ",\"run\":" + (running ? "true" : "false") +
           ",\"ms\":" + stopwatchMs() + "}";
}

bool stopwatchLoop() {
    if (!active) return false;
    const uint16_t exitSec = EXIT_SEC[cfg.swExit < SW_EXIT_COUNT ? cfg.swExit : DEF_SW_EXIT];
    if (!running && exitSec && millis() - idleSince > exitSec * 1000UL) { swClose(); return false; }
    static uint32_t lastFrame = 0;
    if (millis() - lastFrame >= 30) {
        lastFrame = millis();
        drawStopwatch(stopwatchMs(), running);
    }
    return true;
}
