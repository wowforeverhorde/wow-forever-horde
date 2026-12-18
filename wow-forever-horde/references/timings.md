# Measured timings and opening patterns (EU PvP, 14.12.2026)

## Flow timings (MacBook Pro, macOS, WoW: Forever 1.60.1.71427)

| Step | Measured |
|---|---|
| Battle.net Play → ruleset screen | 10.0–10.5 s |
| Select → character creator | 2.5–5 s (4.0 s was still loading once; 4.5 s is safe) |
| Creator → Finish (race, class, sex, Customize, names) | ≈ 6.5 s |
| Finish → server answer | < 1 s |
| Alert → first Finish (one batch, prepared Battle.net) | ≈ 28 s |
| One Okay → Finish retry | ≈ 1.6 s |

## Status history (local time, Europe/Bucharest)

Open windows on 14.12: 02:30–02:32 (2 min), 02:49–02:58 (9), 07:35–07:49 (14, flapping), 13:23–13:25 (2), 14:05–14:06 (1), 14:08–14:09 (1).

- Maybe open → Open came **0–1 min** after the first player report.
- 6 of 13 Maybe open episodes became Open (~46 %). The rest returned to Locked in 1–8 min.
- Clusters: 02:30–03:15, 06:45–08:20, 12:00–14:30. Players' tips: most EU windows 01:00–05:00, from a few seconds to ~5 min, and right after restarts/maintenance (EU maintenance Wednesday 04:00).
- Weak signals (single opener vote, unconfirmed "open" reports) also appeared without any opening (false alarms at 21:33, 21:40, 22:06, 22:18 on 14.12).

## Status API used (https://wowforeverhorde.com/api/skill/status)

`GET /api/skill/status?ruleset=eu-pvp` (free, no key). Returns `state`, `since`, `lastOpen`, `pending`, `realmOnline`, `forecast` (h1, h6) and the worked-out signal lists `strong`, `weak`, `restart`. Error: 400 `unknown_ruleset`.
