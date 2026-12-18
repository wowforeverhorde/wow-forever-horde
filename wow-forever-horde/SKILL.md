---
name: wow-forever-horde
description: Watch the WoW Forever Horde faction lock and, when it opens, launch WoW Forever via computer use and create your Horde character. Use for Horde lock, unlock Horde, faction lock, WoW Forever.
---

# WoW Forever Horde: faction lock skill

Listens to the live status on wowforeverhorde.com. When the Horde faction lock on a WoW: Forever PvP ruleset looks open, it starts WoW: Forever from Battle.net with computer use and creates the Horde character from `config.json` as fast as the game allows.

Full guide for people: `README.md`. Settings: `config.json` (copy of `config.example.json`). Screen positions: `references/calibration.md`. Game messages: `references/game-messages.md`. Measured timings and opening patterns: `references/timings.md`.

**On Windows, read `references/windows.md` first**: it replaces the Mac-only parts below (Python command, keeping the computer awake, opening and quitting apps).

## 0. Before the first run (every new user)

**You lead the setup.** Whatever the user's first message says, start here at once: do not wait for instructions and do not ask the user to teach you anything. You already know the whole workflow; only their answers and their screen are missing.

1. **Check, then ask.** Run `python3 scripts/ho_watch.py check`. It prints `READY`, or `SETUP` with two lists: `ask_user` (answers only the user can give) and `calibrate` (what you measure yourself in step 4).
   - If `config.json` does not exist, copy `config.example.json` to it. If the skill folder is read-only, keep `config.json` in a writable folder and set `WFH_CONFIG=<path>` on every `ho_watch.py` call.
   - Ask for everything in `ask_user` **in one message**, with the options: ruleset (EU PvP, EU Roleplay PvP, US PvP, US Roleplay PvP), race (Orc, Undead, Tauren, Troll), class, sex, first name and second name. Use a form (AskUserQuestion) when available, with typed answers for class and names.
   - All of them are required. If an answer is missing, ask again for that one only. **Never fill in a default, a guess or a name of your own.**
   - Write the answers to `config.json`, then repeat the full character and ruleset back and let the user correct it. Do the same when the answers were already saved from an earlier run.
2. **Tell the user the risks once**, in plain words, and get a clear yes:
   - automating clicks in the game client can break Blizzard's Terms of Use; account action is possible; the user decides and carries the risk; only on their own account and computer;
   - **never create an Alliance character on a PvP ruleset** (one faction per account there);
   - never enter Battle.net credentials into any site, tool or chat (this skill never needs them).
3. **Check prerequisites** (stop and tell the user what is missing):
   - `curl -s -o /dev/null -w '%{http_code}' https://wowforeverhorde.com/api/status` returns 200. If the proxy refuses it, the user adds `wowforeverhorde.com` to allowed domains (claude.ai → Settings → Capabilities; on Team/Enterprise the admin does it).
   - Computer use is on and Battle.net + World of Warcraft are granted (`computer_resolve_access` → `computer_request_access`). Approval ends after 2 h without use or 24 h; **Stop revokes it**.
   - The computer stays awake. Windows: see `references/windows.md`. Mac: the user runs `caffeinate -dimsu &` in Terminal, keeps it plugged in with the lid open, and sets screen saver / display off to Never. Claude cannot run caffeinate itself.
   - Battle.net is open, logged in, game version **WoW: Forever** selected.
4. **Check the screen (calibrate)** if `check` lists anything under `calibrate`, or the user changed race, class or sex, moved the Battle.net window, or changed resolution or WoW window mode. Tell the user you already know the steps and only need to find the buttons on their screen. Follow `references/calibration.md` (one dry run up to the name screen, no Finish). Save the coordinates, measured timings and `calibrated_at` to `config.json`. **Never copy the reference coordinates**: they belong to another screen.
5. Run `check` again. Only on `READY`, tell the user setup is done and that "start listening" starts the watch.

## 1. Listen (the model wakes only on events)

Run in the foreground, again and again (each call returns within ~10 min):

```bash
python3 scripts/ho_watch.py cold 570 <poll_interval_s>   # MODE LIMIT_S INTERVAL_S
```

It prints one JSON line with `event`:

| event | meaning | action |
|---|---|---|
| `SETUP` | a required setting is missing or invalid; nothing is being watched | go back to **0** and complete the listed items |
| `STRONG` | state is Maybe open / Open (or a realm lock field appears) | go to **2** immediately |
| `WEAK` | unconfirmed "open" report, pending vote or opener count | go to **2** (warm start) |
| `RESTART` | realms back online / restart news in the last 30 min | go to **2** |
| `GOODHOURS` | 02:00–04:00, 06:30–09:00, 12:00–15:00 Bucharest | optional warm start |
| `QUIET` | nothing | about once an hour take a tiny `computer_app_screenshot` of Battle.net (keeps approval alive), then call again |

The script refuses to listen until `config.json` is complete. It reads `ruleset` from there (or env `HO_RULESET`) and checks that region's realm status and restart news. Every poll is appended to `scripts/ho_log.jsonl` – use it later to learn lead times.

When the game is prepared and waiting, use `warm` mode: it exits on `STRONG`, or `COOL` after 10 quiet minutes outside good hours → quit WoW and return to `cold`.

## 2. Create – one batch, no screenshots in between

1. `PushNotification`: "Horde signal – taking the screen, don't touch the mouse".
2. Prep: `computer_app_release` if holding app windows; `computer_open_application net.battle.app` (Mac; on Windows the Battle.net app found during setup); one tiny `computer_screenshot` (scale 0.1) as the coordinate reference.
3. One `computer_batch`, with coordinates and waits from `config.json`:
   `left_click bnet_play` → `wait play_to_ruleset` → `left_click ruleset_pvp` → `left_click ruleset_select` → `wait select_to_creator` → `left_click race` → `wait between_picks` → `left_click class` → `wait between_picks` → `left_click sex` → `wait 0.4` → `left_click customize` → `wait customize_to_names` → `left_click name_first` → `type first_name` → `left_click name_second` → `type second_name` → `left_click finish` → `wait after_finish` → `zoom` full screen at scale 0.2.
   Give every click/type an `action_summary`.
4. Read the zoom against `references/game-messages.md`.

Measured 14.12.2026: alert → first Finish ≈ 28 s.

## 3. Retry rules

- **"…unavailable on this ruleset due to population imbalance"** – lock still on. Retry `dialog_okay` → `finish` (no relaunch). While the status is Maybe/Open: bursts of `burst_size` with `burst_gap_s` between, then a zoom.
- **"Creation of that type of character is currently throttled"** – too many tries. Wait `throttled_backoff_s` (30–45 s) before each further Finish for the rest of the window. Spamming is counter-productive.
- **Technical** (disconnect, "No realms are currently available" WOW51900309, stuck login, client closed, Battle.net "Updating") – wait / Reconnect / relaunch, max 3 times, while the status is still Maybe/Open.
- **"You cannot have both a Horde and an Alliance character"** – stop, tell the user an Alliance character exists on that ruleset.
- **Name refused / taken** – stop and ask the user. Never invent a name.
- Keep trying while Maybe/Open, plus `after_locked_extra_min` after it returns to Locked (the site lags), then a `tail_min` tail at one try per `tail_gap_s`; then quit WoW (Mac: `computer_app_menu` → `Wow` → `Quit World of Warcraft`; Windows: `references/windows.md`) and go back to **1**.

## 4. Success

The screen leaves the name editor (character list / new character shown):
**stop immediately** (further blind clicks would land on the character list), `PushNotification` with the result, stop the listener, delete the safety-net scheduled task. Once the account has one Horde character on that ruleset, more can be created any time, even while locked.

## Batch hygiene

- A batch is blind: never loop clicks on `ruleset_select` – on the creator screen that spot is **Customize**.
- "Pointer is not where Claude left it" / "user is typing" → screenshot, rerun from the failed step; remind the user not to touch mouse/keyboard.
- After any Stop / emergency stop: `computer_request_access` again before the next action.
- The creator may open on Alliance/Human: clicking the Horde race switches faction automatically.

## Unattended runs (overnight)

- Keep one safety-net scheduled task (`send_later`, every 60 min) whose message restarts the listener if it is not running and re-arms itself.
- Background processes stop a few minutes after a reply ends: run the listener in the foreground inside an active turn, or let the safety net restart it.
- Cost: a quiet hour ≈ 6–7 short tool calls; open windows cost more.
