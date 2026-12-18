#!/usr/bin/env python3
"""Watch wowforeverhorde.com/api/skill/status for one ruleset (config.json) and exit on the next event worth acting on.

Usage: ho_watch.py MODE [LIMIT_S] [INTERVAL_S]
  MODE = check -> Only validate config.json. Prints READY (exit 0) or SETUP (exit 2).
  MODE = cold  -> WoW closed. Exit on STRONG, WEAK, GOODHOURS or RESTART.
  MODE = warm  -> WoW waiting on the name screen. Exit on STRONG, or COOL
                  (no weak signal for 10 min, outside good hours, no recent restart).
cold and warm validate config.json first and exit with SETUP, listing what is missing,
instead of listening with guessed settings. WFH_CONFIG can point to another config file.
Exits with QUIET at LIMIT_S (default 570 s) so the caller can do a visual check.
Every poll is appended to ho_log.jsonl for later lead-time analysis.
Prints one JSON line: {"event": ..., ...snapshot}.
"""
import json
import os
import sys
import time
import urllib.request
from datetime import datetime, timezone, timedelta

URL = os.environ.get("WFH_API", "https://wowforeverhorde.com/api/skill/status")
HERE = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.dirname(HERE)


CONFIG_PATH = os.environ.get("WFH_CONFIG") or os.path.join(SKILL_DIR, "config.json")

RULESETS = ("eu-pvp", "eu-rppvp", "us-pvp", "us-rppvp")
CHOICES = {
    "race": ("Orc", "Undead", "Tauren", "Troll"),
    "class": ("Warrior", "Hunter", "Mage", "Rogue", "Priest", "Warlock", "Paladin", "Druid", "Shaman"),
    "sex": ("Male", "Female"),
}
COORDS = ("bnet_play", "ruleset_pvp", "ruleset_select", "race", "class", "sex", "customize",
          "name_first", "name_second", "finish", "dialog_okay")


def _config():
    """Return (config, error). utf-8-sig also reads files saved by Windows Notepad. A missing file is not an error: every setting is then missing."""
    try:
        with open(CONFIG_PATH, encoding="utf-8-sig") as f:
            data = json.load(f)
    except FileNotFoundError:
        return {}, None
    except (OSError, ValueError) as ex:
        return {}, f"config.json cannot be read: {ex}"
    return (data, None) if isinstance(data, dict) else ({}, "config.json is not a JSON object")


CONFIG, CONFIG_ERROR = _config()
KEY = os.environ.get("HO_RULESET") or CONFIG.get("ruleset")


def _section(config, key):
    value = config.get(key)
    return value if isinstance(value, dict) else {}


def _is_numbers(value, count):
    return (isinstance(value, list) and len(value) == count
            and all(isinstance(n, (int, float)) and not isinstance(n, bool) for n in value))


def setup_gaps(config, ruleset):
    """Return what still blocks a run: answers to ask the user for, and calibration to measure."""
    ask, calibrate = [], []
    if ruleset not in RULESETS:
        ask.append("ruleset")
    character = _section(config, "character")
    for key, allowed in CHOICES.items():
        if str(character.get(key) or "").strip().lower() not in [a.lower() for a in allowed]:
            ask.append(f"character.{key}")
    for key in ("first_name", "second_name"):
        if not str(character.get(key) or "").strip():
            ask.append(f"character.{key}")
    if not config.get("calibrated_at"):
        calibrate.append("calibrated_at")
    if not _is_numbers(config.get("screen_frame"), 2):
        calibrate.append("screen_frame")
    coords = _section(config, "coords")
    calibrate += [f"coords.{k}" for k in COORDS if not _is_numbers(coords.get(k), 2)]
    return {"ask_user": ask, "calibrate": calibrate}


LOG = os.path.join(HERE, "ho_log.jsonl")
RECENT_WINDOW = 10 * 60
COOL_AFTER = 10 * 60
RESTART_WINDOW = 30 * 60


def _bucharest_tz():
    """Europe/Bucharest with summer time. zoneinfo needs tz data (missing on some Windows
    Pythons), so fall back to the EU rule: UTC+3 from the last Sunday of March 01:00 UTC
    to the last Sunday of October 01:00 UTC, UTC+2 otherwise."""
    try:
        from zoneinfo import ZoneInfo
        return ZoneInfo("Europe/Bucharest")
    except Exception:
        return None


BUCHAREST = _bucharest_tz()


def _last_sunday_utc(year, month):
    d = datetime(year, month + 1, 1, 1, tzinfo=timezone.utc) - timedelta(days=1)
    return d - timedelta(days=(d.weekday() + 1) % 7)


def bucharest_now():
    if BUCHAREST is not None:
        return datetime.now(BUCHAREST)
    utc = datetime.now(timezone.utc)
    summer = _last_sunday_utc(utc.year, 3) <= utc < _last_sunday_utc(utc.year, 10)
    return utc.astimezone(timezone(timedelta(hours=3 if summer else 2)))
GOOD_HOURS = [((2, 0), (4, 0)), ((6, 30), (9, 0)), ((12, 0), (15, 0))]


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()


def in_good_hours(now=None):
    t = bucharest_now() if now is None else now
    m = t.hour * 60 + t.minute
    return any(a[0] * 60 + a[1] <= m < b[0] * 60 + b[1] for a, b in GOOD_HOURS)


def snapshot():
    req = urllib.request.Request(f"{URL}?ruleset={KEY}&t={int(time.time()*1000)}",
                                 headers={"Cache-Control": "no-store",
                                          "User-Agent": "wowforeverhorde-skill/2.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        d = json.load(r)
    return {
        "at": d.get("at"),
        "state": d.get("state"),
        "strong": d.get("strong") or [],
        "weak": d.get("weak") or [],
        "restart": d.get("restart") or [],
        "realm_online": d.get("realmOnline") is not False,
        "pending": d.get("pending"),
        "last_open": d.get("lastOpen"),
        "forecast": d.get("forecast"),
        "good_hours": in_good_hours(),
    }


def log(obj):
    try:
        with open(LOG, "a") as f:
            f.write(json.dumps(obj) + "\n")
    except OSError:
        pass


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "cold"
    gaps = setup_gaps(CONFIG, KEY)
    if CONFIG_ERROR or any(gaps.values()):
        print(json.dumps({"event": "SETUP", "mode": mode, "error": CONFIG_ERROR, **gaps}))
        return 2
    if mode == "check":
        print(json.dumps({"event": "READY", "ruleset": KEY, "character": CONFIG["character"]}))
        return 0
    limit = float(sys.argv[2]) if len(sys.argv) > 2 else 570
    interval = float(sys.argv[3]) if len(sys.argv) > 3 else 5.0
    t0 = time.time()
    last_weak = time.time()  # in warm mode, count the cool-down from start
    snap, errors = None, 0

    def out(event):
        print(json.dumps({"event": event, "mode": mode, **(snap or {})}))

    while True:
        try:
            snap = snapshot()
            errors = 0
            log(snap)
            if snap["strong"]:
                out("STRONG"); return 0
            if snap["weak"] or snap["restart"]:
                last_weak = time.time()
            if mode == "cold":
                if not snap["realm_online"]:
                    pass  # realms down: nothing to launch yet, keep waiting
                elif snap["weak"]:
                    out("WEAK"); return 0
                elif snap["restart"]:
                    out("RESTART"); return 0
                elif snap["good_hours"]:
                    out("GOODHOURS"); return 0
            else:
                if (not snap["good_hours"] and time.time() - last_weak > COOL_AFTER):
                    out("COOL"); return 0
        except Exception as ex:  # transient errors: keep polling
            errors += 1
            snap = {"error": str(ex), "consecutive_errors": errors}
            log({"at": datetime.now(timezone.utc).isoformat(timespec="seconds"), **snap})
        if time.time() - t0 > limit:
            out("QUIET"); return 3
        time.sleep(interval)


if __name__ == "__main__":
    sys.exit(main())
