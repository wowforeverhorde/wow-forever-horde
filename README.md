<p align="center">
  <a href="https://wowforeverhorde.com"><img src="assets/logo-horizontal.png" alt="WoW Forever Horde" width="520"></a>
</p>

<h1 align="center">WoW Forever population imbalance error: Horde fix</h1>

<p align="center">
  <b>Is Horde locked on WoW: Forever? Live status, alerts and a free Claude skill that creates your Horde character the moment the lock opens.</b>
</p>

<p align="center">
  <a href="https://wowforeverhorde.com"><img src="https://img.shields.io/badge/Live_status-wowforeverhorde.com-e14b32?style=for-the-badge" alt="Live status on wowforeverhorde.com"></a>
  <a href="https://github.com/wowforeverhorde/wow-forever-horde-population-imbalance-fix/releases/latest/download/wow-forever-horde.zip"><img src="https://img.shields.io/badge/Download-Claude_skill_(free)-f2e3cb?style=for-the-badge" alt="Download the Claude skill"></a>
</p>

<p align="center">
  <a href="https://ko-fi.com/wowforeverhorde"><img src="https://img.shields.io/badge/Ko--fi-Donate-FF5E5B?logo=kofi&logoColor=white" alt="Donate on Ko-fi"></a>
  <a href="https://buymeacoffee.com/wowforeverhorde"><img src="https://img.shields.io/badge/Buy_Me_a_Coffee-Donate-FFDD00?logo=buymeacoffee&logoColor=black" alt="Buy Me a Coffee"></a>
  <a href="https://www.paypal.com/paypalme/flowwerpowwer"><img src="https://img.shields.io/badge/PayPal-Donate-003087?logo=paypal&logoColor=white" alt="Donate with PayPal"></a>
  <a href="https://revolut.me/razvancsst"><img src="https://img.shields.io/badge/Revolut-Donate-191C1F?logo=revolut&logoColor=white" alt="Donate with Revolut"></a>
</p>

<a href="https://wowforeverhorde.com"><img src="assets/hero-locked.webp" alt="The Horde gate, chained shut"></a>

## The population imbalance error

On WoW: Forever, the **PvP** and **RP-PvP** rulesets stop new characters of the faction with more players. When Horde is blocked, character creation ends with:

> *This faction is currently unavailable on this ruleset due to population imbalance.*

The lock lifts for short windows, sometimes only a minute or two, often at night. Once your account has **one** Horde character on that ruleset, you can make more there at any time. So you only need to get through once.

## wowforeverhorde.com

Everything is free, for Horde players on EU and US.

| | |
|---|---|
| **[Live status](https://wowforeverhorde.com)** | Locked, Maybe or Open, checked every few seconds, for all four rulesets |
| **[EU PvP](https://wowforeverhorde.com/wow-forever-horde-locked-eu-pvp)** · **[EU RP-PvP](https://wowforeverhorde.com/wow-forever-horde-locked-eu-rp-pvp)** · **[US PvP](https://wowforeverhorde.com/wow-forever-horde-locked-us-pvp)** · **[US RP-PvP](https://wowforeverhorde.com/wow-forever-horde-locked-us-rp-pvp)** | One page per ruleset, with its own history and forecast |
| **[Alarm](https://wowforeverhorde.com/wow-forever-horde-open-alarm)** | Leave it open overnight: it keeps your screen on and sounds a war drum when Horde opens |
| **[History](https://wowforeverhorde.com/wow-forever-horde-locked-history)** | Every opening: when it started, how long it lasted |
| **[Population imbalance fix](https://wowforeverhorde.com/wow-forever-population-imbalance-fix)** | What the error means and what actually works |
| **[Can't create a Horde character?](https://wowforeverhorde.com/wow-forever-cant-create-horde-character)** | Step-by-step guide: what to have ready so you are fast when it opens |
| **[Is Horde fixed?](https://wowforeverhorde.com/is-wow-forever-horde-fixed)** | Questions and answers about the lock |
| **[Player stories](https://wowforeverhorde.com/wow-forever-horde-locked-player-stories)** | Players who got in, with screenshots and how they did it. [Post yours](https://wowforeverhorde.com/wow-forever-horde-locked-player-stories/new) |
| **[Free API](https://wowforeverhorde.com/wow-forever-population-imbalance-api)** | The same live status as JSON, for your Discord bot, addon or stream overlay |

<a href="https://wowforeverhorde.com/wow-forever-horde-open-alarm"><img src="assets/drum-night.webp" alt="A war drum at night"></a>

## The Claude skill (this repository)

Claude can't remove the lock, but it can do the waiting. The skill in [`wow-forever-horde/`](wow-forever-horde) listens to the live status from wowforeverhorde.com and, when Horde opens, starts WoW: Forever on your own Mac or Windows PC and creates the character you chose, using Claude's computer use. It stops by itself when the character exists.

More on the site: **[Claude skill for the population imbalance](https://wowforeverhorde.com/wow-forever-claude-skill-fix-population-imbalance)**.

### Install

1. **[Download `wow-forever-horde.zip`](https://github.com/wowforeverhorde/wow-forever-horde-population-imbalance-fix/releases/latest/download/wow-forever-horde.zip)** (also on [wowforeverhorde.com](https://wowforeverhorde.com/wow-forever-claude-skill-fix-population-imbalance)). Don't unpack it.
2. Claude app: **Plugins → Add → Upload plugin**. Claude Code: copy the folder to `~/.claude/skills/wow-forever-horde/`.
3. Allow the domain **wowforeverhorde.com** in Claude's settings, and turn on **Computer use** in the Claude desktop app.
4. Say: **"Use wow-forever-horde to get me a Horde character."**

The full guide, with setup, overnight use, settings and troubleshooting, is in the **[skill's README](wow-forever-horde/README.md)**.

> **Risk:** the skill clicks inside the World of Warcraft client. Blizzard's Terms of Use may treat that as automation. You use it on your own account, at your own risk.

<a href="https://wowforeverhorde.com/wow-forever-horde-locked-player-stories"><img src="assets/hero-open.webp" alt="The Horde gate, open"></a>

## Support

The site and the skill are free and stay free. If they got you in, a donation keeps them running for the next player. It unlocks nothing.

**[Donate on wowforeverhorde.com](https://wowforeverhorde.com/donate)** · [Ko-fi](https://ko-fi.com/wowforeverhorde) · [Buy Me a Coffee](https://buymeacoffee.com/wowforeverhorde) · [PayPal](https://www.paypal.com/paypalme/flowwerpowwer) · [Revolut](https://revolut.me/razvancsst)

Found a bug in the skill? [Open an issue](https://github.com/wowforeverhorde/wow-forever-horde-population-imbalance-fix/issues).

---

<sub>Fan-made, not affiliated with Blizzard Entertainment. World of Warcraft and WoW: Forever are trademarks of Blizzard Entertainment. The skill is provided as is, without warranty.</sub>
