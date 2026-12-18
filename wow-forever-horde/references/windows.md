# Windows notes

Read this before setup when the user's computer runs Windows. The workflow in `SKILL.md` is the same; only the points below differ. **This path has not been tested on a real Windows PC yet**: tell the user so, and look at the screen (small screenshot) after each step of the first run.

## Python

- Try `python3`, then `python`, then `py -3`, and use the first that reports Python 3.7 or later, wherever `SKILL.md` says `python3`.
- A `python` that only opens the Microsoft Store is not Python. If none works, ask the user to install Python 3 from python.org, then try again.
- In PowerShell, set the config path with `$env:WFH_CONFIG = "C:\path\config.json"` before the call. In PowerShell 5, `curl` is another command: use `curl.exe`, with `-o NUL` instead of `-o /dev/null`.

## Before the screen check

- Computer use: turned on in the Claude desktop app. Windows has no Accessibility or Screen Recording switches to grant.
- Keep the PC awake: Settings → System → Power (Windows 10: Power & sleep), screen and sleep set to Never while plugged in. No screen saver, screen not locked, lid open. `caffeinate` does not exist on Windows.
- Do not run Battle.net or WoW **as administrator**: Windows blocks clicks from a normal app into an administrator app. If clicks do nothing, check this first.
- Claude cannot answer a Windows administrator (UAC) prompt. Let Battle.net finish its updates before arming.
- With several monitors, keep Battle.net and WoW on the main one.
- If screenshots of the game are black, ask the user to change the game's display mode to a windowed one, then calibrate again.

## Differences in the flow

- **Opening Battle.net**: `net.battle.app` is the Mac identifier. Ask for access to the apps by their Windows names (`Battle.net`, `World of Warcraft`) and open what the access tool resolves them to.
- **Quitting WoW**: there is no app menu bar. Use the game's own exit button, or Alt+F4 with the WoW window in front. Confirm with a screenshot that it closed.
- **Tools**: if a tool named in `SKILL.md` is missing on this computer, use the closest one offered. Never use scripts or other click programs instead of computer use.
- **Calibration**: always measure. Also measure again after a change of display scaling (100 %, 125 %, 150 %) or main monitor.
- **Timings**: the saved defaults come from a Mac. Measure both loading times before the first armed run.
