# Calibration – screen positions and timings

The batch clicks fixed positions, so they must match the user's screen. Positions are in the **full-screen screenshot frame** that `computer_screenshot` reports (for example `coordinate frame: 1372x891` on a 14-inch MacBook Pro). Recalibrate when the screen, resolution, display scaling (Windows), Battle.net window position/size or the WoW window mode changes.

## Reference values – do not copy into `config.json` (MacBook Pro 14", frame 1372×891, WoW full screen, Battle.net window default position)

| Key | Where | Position |
|---|---|---|
| `bnet_play` | Battle.net → blue **Play** button (WoW: Forever selected) | 246, 665 |
| `ruleset_pvp` | "Choose Your Gameplay Ruleset" → **PvP** card | 579, 390 |
| `ruleset_select` | **Select** button, bottom right | 1273, 859 |
| `race` | Horde column, 2nd icon = **Undead** | 205, 213 |
| `class` | class bar at the bottom, 3rd icon = **Mage** | 542, 828 |
| `sex` | top centre, left icon = **Body 1 (male)** | 658, 63 |
| `customize` | **Customize** button, bottom right | 1245, 845 |
| `name_first` | Full Name → **Main Name** field | 558, 70 |
| `name_second` | Full Name → **Secondary Name** field | 813, 70 |
| `finish` | **Finish** button, bottom right (same spot as Customize) | 1245, 845 |
| `dialog_okay` | **Okay** on the error dialog, centre | 685, 485 |

Other Horde races in the same column (frame 1372×891): Orc 205,143 · Undead 205,213 · Tauren ≈205,285 · Troll ≈205,355. Classes left→right: Warrior, Hunter, Mage, Rogue, Priest, Warlock, Paladin, Druid, Shaman (Mage ≈ 542,828; spacing ≈ 70 px).

## Calibration run (once per user/screen, no Finish)

1. Open Battle.net, select WoW: Forever, take `computer_screenshot` (scale 0.6). Note the Play button centre.
2. Click Play. Take a tiny screenshot every ~1 s from 6 s on, until the ruleset screen shows. Record the time as `play_to_ruleset` (+0.3 s margin).
3. Screenshot the ruleset screen; note the PvP card and Select. Click PvP, then Select.
4. Take tiny screenshots every 0.5 s until the character creator shows. Record `select_to_creator` (+0.5 s margin).
5. Screenshot the creator; note the race icon, class icon and male body icon. Click them; zoom to verify.
6. Click Customize; screenshot; note both name fields and Finish. Type the names; zoom to confirm the green tick (name available).
7. **Do not click Finish** unless the user wants to test the lock message. If they do: the error dialog appears; note the Okay button.
8. Save `screen_frame`, every position and timing, and `calibrated_at` (today's date) in `config.json`, then quit WoW. `dialog_okay` is the only position you may estimate if the dialog was not shown: scale the reference value to this screen frame, and correct it at the first real error dialog.

## Tips

- Use `zoom` on regions to read small UI text instead of full-size screenshots.
- If the creator opens on Alliance, the Horde race click switches faction; no separate faction click is needed.
- Keep the Battle.net window where it was during calibration. Moving it moves `bnet_play`.
