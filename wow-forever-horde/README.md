# wow-forever-horde

A Claude skill that waits for the **Horde faction lock** on a WoW: Forever PvP ruleset to open and then **creates your Horde character for you**, using Claude's computer use on your own Mac or Windows PC.

> **Read the risks section before you use it.** This skill clicks inside the World of Warcraft client. Blizzard's Terms of Use may treat that as automation. You use it on your own account, at your own risk.

---

## Contents

1. [What it does](#1-what-it-does)
2. [How it works](#2-how-it-works)
3. [Risks – read first](#3-risks--read-first)
4. [Requirements](#4-requirements)
5. [Installation](#5-installation)
6. [First-time setup](#6-first-time-setup)
7. [Daily use](#7-daily-use)
8. [Leaving it running overnight](#8-leaving-it-running-overnight)
9. [Settings reference (`config.json`)](#9-settings-reference-configjson)
10. [What the game messages mean](#10-what-the-game-messages-mean)
11. [Troubleshooting](#11-troubleshooting)
12. [FAQ](#12-faq)
13. [Files in this skill](#13-files-in-this-skill)
14. [Credits and disclaimer](#14-credits-and-disclaimer)

---

## 1. What it does

On WoW: Forever, the **PvP** and **Roleplay-PvP** rulesets temporarily block new characters of the faction that has more active players. When Horde is blocked, the game shows:

> *This faction is currently unavailable on this ruleset due to population imbalance.*

The lock lifts for short windows – sometimes only one or two minutes, often at night. This skill:

- **listens** to the live status from wowforeverhorde.com every few seconds, at almost no cost while nothing happens;
- **reacts** to early signals (*Maybe open*, *Open*, fresh player reports, server restarts);
- **opens WoW: Forever** from Battle.net and goes through character creation in one fast sequence (~28 s from alert to the first *Finish*);
- **retries** with the right pacing while the window lasts, and **stops by itself** when the character exists;
- **notifies you** (desktop / phone push) when it starts and when it succeeds.

Once your account has **one** Horde character on that ruleset, you can create more Horde characters there at any time, even while the lock is back on. So the skill only needs to win once.

## 2. How it works

```
 every 5 s                      on a signal                         result
┌────────────────────┐  STRONG  ┌──────────────────────────────┐  ┌──────────────────────────┐
│ scripts/ho_watch.py │ ───────► │ computer use, one batch:     │─►│ population imbalance →   │
│ reads the status API│  WEAK    │ Battle.net Play → PvP →      │  │   retry Okay → Finish    │
│ (no model cost)     │  RESTART │ Select → race → class → sex →│  │ throttled → wait 30–45 s │
└────────────────────┘          │ Customize → names → Finish   │  │ character list → SUCCESS │
          ▲                      └──────────────────────────────┘  └──────────────────────────┘
          └──────────── back to listening when the window closes ◄──────────────┘
```

- **Listening** runs as a small Python script in Claude's workspace. Claude itself only "wakes up" when the script reports an event, or every ~10 minutes.
- **Signals** (from the wowforeverhorde.com API):
  - `STRONG` – status is *Maybe open* or *Open*;
  - `WEAK` – an unconfirmed "I created Horde" report or a vote in progress;
  - `RESTART` – servers just came back online, or a patch/restart was announced;
  - `GOODHOURS` – inside the hours when windows usually happen.
- **Creation** uses fixed screen positions learned during a one-time calibration, so the clicks happen without pauses to look at the screen.

## 3. Risks – read first

- **Blizzard's rules.** Automating clicks in the game client may break Blizzard's Terms of Use. Warnings, suspensions or bans are possible. Nobody can promise it is safe.
- **Your account only.** Use it only on your own Battle.net account, on your own computer.
- **Never create an Alliance character on a PvP ruleset.** On PvP an account can hold only one faction. A single Alliance character blocks Horde there for that account.
- **Never type your Battle.net password** into any website, tool or chat. This skill never asks for it.
- **Status data comes from players.** It can be wrong or late. The game always has the last word.
- **It takes over your screen** for ~30 seconds when it acts. Don't use the computer for anything important while it is armed.
- **The safest option** is still to get the alert and create the character yourself.

## 4. Requirements

| What | Why |
|---|---|
| A Claude plan with **computer use** (Claude desktop app) | Claude clicks in Battle.net and WoW |
| **macOS 14 or later, or Windows**, with the **Claude desktop app** open and online | The bridge between Claude and your computer |
| **Windows only:** Python 3 from python.org, if Claude says it is missing | Runs the status script |
| **Battle.net** installed, logged in, **WoW: Forever** selected | Claude starts the game from there |
| Network access to **wowforeverhorde.com** from Claude's workspace | Listening to the status |
| A computer that does not sleep | Nothing works while it sleeps |

Tested on: MacBook Pro 14", macOS, WoW: Forever 1.60.1.71427, EU PvP. **Windows is supported but not tested by us yet**: stay at the computer for the first screen check.

## 5. Installation

1. Download `wow-forever-horde.zip` (or this folder). Don't unpack it for the Claude app.
2. Add it to Claude as a skill (Claude app: **Plugins → Add → Upload plugin**, or **Customize → Skills → + → Create skill → Upload a skill** in older versions), **or** for Claude Code copy the folder to:
   - your project: `.claude/skills/wow-forever-horde/`, or
   - your user skills: `~/.claude/skills/wow-forever-horde/`.
3. Allow the domain **wowforeverhorde.com** for Claude's network: claude.ai in a browser → **Settings → Capabilities** → allowed domains. On Team/Enterprise plans an admin sets this in Organization settings.
4. In the Claude desktop app, turn on **Computer use**.

## 6. First-time setup

You don't have to teach Claude anything: the skill already knows every step. Send one message, such as **"Use wow-forever-horde to get me a Horde character."** Claude takes it from there. It will:

1. **Ask for your character**: ruleset (EU/US, PvP/RP-PvP), race, class, sex, first and second name (WoW: Forever uses two names). All of them are required: the listener does not start while one is missing. Claude saves them in `config.json`.
2. **Explain the risks** and wait for your OK.
3. **Ask for access** to Battle.net and World of Warcraft. Choose **Allow for this session**. The approval lasts until 2 hours without use or 24 hours at most.
4. **Check your screen** (calibrate) once, because buttons sit in different places on different screens: start the game, walk through character creation up to the name screen **without** pressing Finish, and record where each button is and how long each screen takes to load. Don't touch the mouse during this minute.

### Prepare a Mac

```bash
# keep the Mac awake while the skill is armed (leave this Terminal window open)
caffeinate -dimsu
```

- System Settings → Lock Screen → *Start Screen Saver when inactive* and *Turn display off* → **Never** (on power adapter).
- Keep the laptop plugged in with the lid open.
- Leave the Battle.net window where it was during calibration.

### Prepare a Windows PC

- Settings → System → **Power** (Windows 10: **Power & sleep**) → set screen and sleep to **Never** while plugged in. Turn the screen saver off.
- Keep the PC plugged in, the lid open and the screen unlocked.
- Open Battle.net normally, **not** with *Run as administrator*: Windows would block Claude's clicks.
- With several monitors, keep Battle.net and the game on the main one.
- Leave the Battle.net window where it was during calibration.

## 7. Daily use

- Say **"start listening"** (or "pornește"). Claude closes WoW (it starts it itself on a signal) and runs the listener.
- When a signal arrives you get a notification: *"Horde signal – taking the screen"*. **Let go of the mouse and keyboard.**
- If the lock is still on, Claude keeps retrying at the right pace while the window lasts, then closes WoW and listens again.
- On success you get a notification and everything stops.
- To stop: tell Claude **"stop"** in a message. Avoid the Stop button while it is clicking – it cancels the computer access and needs a new approval.

## 8. Leaving it running overnight

Most EU PvP windows reported by players are between **01:00 and 05:00** (Romanian time) and right after server restarts.

Checklist before bed:

- [ ] computer plugged in, lid open
- [ ] Mac: `caffeinate -dimsu` running. Windows: sleep set to Never, screen not locked
- [ ] screen lock / screen saver set to Never
- [ ] Claude desktop app open, computer use on, access approved (*Allow for this session*)
- [ ] Battle.net open, logged in, WoW: Forever selected, window not moved
- [ ] phone notifications for the Claude app on
- [ ] macOS or Windows updates paused (no restart at night)
- [ ] say "start listening" and don't touch the computer afterwards

Claude keeps a **safety-net reminder** every hour: if the listener stopped for any reason, it restarts it. It also takes a tiny Battle.net screenshot about once an hour so the access approval does not expire after 2 idle hours.

What can still stop it: the computer sleeping or losing internet, the Claude app closing, your plan's usage limit, or a Stop press.

## 9. Settings reference (`config.json`)

Copy `config.example.json` to `config.json`. Claude fills it in during setup; you can edit it by hand. Settings marked *required* start empty, and the listener refuses to run until they are filled.

| Key | Meaning | Default |
|---|---|---|
| `ruleset` | `eu-pvp`, `eu-rppvp`, `us-pvp`, `us-rppvp` | required |
| `character.race` / `class` / `sex` | what to create | required |
| `character.first_name` / `second_name` | the two names (your own) | required |
| `screen_frame` | screenshot frame the coordinates belong to | required, measured on your screen |
| `calibrated_at` | date of the last screen check | required, set by Claude |
| `coords.*` | click positions (see `references/calibration.md`) | required, measured on your screen |
| `timings_s.play_to_ruleset` | wait after Play | 10.3 |
| `timings_s.select_to_creator` | wait after Select | 4.5 |
| `timings_s.between_picks` | pause between race/class/sex | 0.6 |
| `timings_s.customize_to_names` | wait after Customize | 1.0 |
| `poll_interval_s` | how often the status is checked | 5 |
| `retry.burst_size` / `burst_gap_s` | quick retries while Maybe/Open | 3 / 1.5 |
| `retry.throttled_backoff_s` | wait after "throttled" | 40 |
| `retry.after_locked_extra_min` | keep trying after status returns to Locked | 5 |
| `retry.tail_min` / `tail_gap_s` | slow tail before closing WoW | 10 / 45 |

## 10. What the game messages mean

| Message | Meaning | What the skill does |
|---|---|---|
| *This faction is currently unavailable on this ruleset due to population imbalance.* | Lock is on | Okay → Finish again, paced |
| *Creation of that type of character is currently throttled* | Too many tries | Waits 30–45 s between tries |
| *You cannot have both a Horde and an Alliance character* | Alliance char on that ruleset | Stops and tells you |
| No green tick next to the name | Name taken/invalid | Stops and asks you |
| *No realms are currently available (WOW51900309)* | Realms restarting | Reconnects, max 3 tries |
| Battle.net shows *Updating* | Game patch | Waits for Play |
| Character list with your new Horde character | **Done** | Stops, notifies you |

## 11. Troubleshooting

| Problem | Fix |
|---|---|
| The listener answers `SETUP` | A required setting is missing. Claude asks you for it, or checks your screen again. |
| "Request to wowforeverhorde.com refused" | Allow `wowforeverhorde.com` in Settings → Capabilities (step 5.3). |
| Claude keeps asking for permission | A Stop press or 2 idle hours cancelled access. Approve once with *Allow for this session* and don't press Stop. |
| "Pointer is not where Claude left it" | You moved the mouse while it was clicking. Claude takes a screenshot and resumes. |
| Clicks land in the wrong place | The Battle.net window moved or the resolution changed – ask Claude to **recalibrate**. |
| It clicked too early and missed a screen | Loading got slower (patch, slow disk). Recalibrate, or raise `timings_s` by 1–2 s. |
| Windows: Claude moves the pointer but clicks do nothing | Battle.net or WoW runs as administrator. Close both and open Battle.net normally. |
| Windows: Claude sees a black screen instead of the game | Set the game to a windowed display mode, then ask Claude to **recalibrate**. |
| Nothing happens at night | The computer slept, Claude app closed, or usage limit reached. Check the overnight checklist. |
| Lots of "throttled" messages | Pacing too fast – raise `retry.throttled_backoff_s`. |

## 12. FAQ

**Does it install anything?** No. It is a set of instructions for Claude plus a small status script; no game files touched, no memory reading.

**Does it work on Normal or Roleplay rulesets?** Those have no faction lock, so you don't need it there.

**Why does it create the character so fast instead of letting me design it?** Windows can close within a minute. Once one Horde character exists, you can make your real one at leisure (and delete the quick one).

**Can I use my own names, race, class?** Yes – `config.json`, or tell Claude during setup.

**How much does it cost in usage?** While nothing happens, about 6–7 short steps per hour. During a window, more.

**Can it run while I use the computer?** It can listen, but when it acts it takes the screen for ~30 s. If you move the mouse during that time it pauses and resumes.

## 13. Files in this skill

| File | Purpose |
|---|---|
| `SKILL.md` | Instructions Claude follows |
| `README.md` | This guide |
| `config.example.json` | Settings template (copy to `config.json`) |
| `scripts/ho_watch.py` | Status listener (Python 3, standard library only) |
| `references/windows.md` | What differs on Windows |
| `references/calibration.md` | Screen positions and how to recalibrate |
| `references/game-messages.md` | In-game messages and actions |
| `references/timings.md` | Measured timings and opening patterns |

## 14. Credits and disclaimer

- Status data: **wowforeverhorde.com**. Free: if it got you in, you can [donate](https://wowforeverhorde.com/donate). A donation unlocks nothing.
- Built for **[wowforeverhorde.com](https://wowforeverhorde.com)**.
- Fan-made. Not affiliated with, endorsed or supported by Blizzard Entertainment. World of Warcraft and WoW: Forever are trademarks of Blizzard Entertainment.
- Provided as is, without warranty. You decide to use it and you carry the consequences for your account.
