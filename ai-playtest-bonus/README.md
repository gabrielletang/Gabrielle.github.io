# AI Agents as Playtesters — Bonus Project

**Folder layout**

| Folder / file | Contents |
|---|---|
| `water-sort/`, `gem-match/`, `2048/`, `retroban/` | Game source code. `a/` = original version, `b/` = modified version |
| `agent/` | AI playtester agent code (browser harness + prompt builder + score collector) |
| `AGENT_PROMPT.md` | The exact prompt given to every AI trial |
| `logs/` | 40 AI conversation logs: instructions given to the agent + every action + its full response |
| `action-logs/` | Raw browser action log of each AI trial |
| `results/ai_scores.csv` | All AI scores: game, version, Trial 1–5, three 1–10 ratings |
| `results/human_scores.csv` | All human scores: anonymous participant ID (P01–P06), game, version, which version was played first, three 1–10 ratings |
| `results/human_play_order.csv` | Random play-order assignment per participant and game |
| `index.html` | Start page for human players |

## Models and tools used

| Step | Model / tool |
|---|---|
| Game modification | Claude Opus 5.5 (Anthropic), one Claude session |
| AI playtesting | Claude Opus 5.5 (Anthropic), 40 separate new Claude agent sessions (one per trial), each driving headless Chromium via Playwright (Python) through `agent/server.py` + `agent/ctl.py` |
| Hosting | GitHub Pages |
| Score analysis | Python (`agent/collect.py`) and a spreadsheet |

Prompt: `AGENT_PROMPT.md` (playtester instructions) + the browser how-to appended by `agent/make_prompt.py`; the full text each trial received is reproduced at the top of its log in `logs/`. No API keys are used or stored in this repository.

A/B test of four web mini-games: can an LLM agent rate the gameplay experience the way human players do?

Every game has two versions, served side by side from this repository:

- **Version A (`a/`)** — the original game, unchanged.
- **Version B (`b/`)** — the same game with **one** design element changed.

Neutral folder names (`a`, `b`) are used so neither the agent nor the human players can tell from the URL which version is modified.

## Game modifications

| Game | Original source | Design element changed | What exactly changed (only file(s) that differ) |
|---|---|---|---|
| Water Sort | [mashukui/web-games](https://github.com/mashukui/web-games) (`water-sort/`) | Visual design – selection feedback | `index.html`: the selected tube now lifts higher, is outlined in bright yellow with a pulsing glow, and has a ▼ marker above it. Original: small 10px lift and slightly lighter border. |
| Gem Match | [gamelabz/html5-game-match-3](https://github.com/gamelabz/html5-game-match-3) | Difficulty – move budget | `game.js`, `index.html`: 30 moves per board instead of 20. |
| 2048 | [Hanazar-Games/2048-Original @ d562362](https://github.com/Hanazar-Games/2048-Original/tree/d5623620faa81a7f11dc92fa1dca235a64e96063) | Instructions / tutorial | `index.html`: the one-sentence "How to play" is replaced by a 5-step explanation (goal, move, merge, new tile, game over), a worked example of one row merging, and a tip. |
| Retroban (Sokoban) | [607011/Retroban](https://github.com/607011/Retroban) | Visual design – interface contrast | `index.html`: black page background, white text, and the game board drawn brighter with higher contrast (`filter: brightness(1.45) contrast(1.25)`). Levels, layout and rules unchanged. |

Everything else is identical between A and B (check with `diff -r <game>/a <game>/b`).

**Shared harness change (identical in A and B):** a few lines at the top of each `index.html` give each version its own saved-data space in the browser (best score, progress). Without it, both versions live on the same website and would share saved scores, so playing one would leak into the other.

**Independence:** the modifications were made in one Claude session (the "modification agent"). Every A/B trial was played by a separate, brand-new Claude agent session that received only the fixed playtester prompt and one URL. The testers had no access to the modification session's context, did not know which version (if any) was modified, and were told not to read page source. Limitation: both are Claude models, and the tester sessions were launched by the modification session (see report).

## Experimental procedure

### AI playtesting
- Agent: a fresh Claude agent session per trial (40 sessions), driving a real headless Chromium browser through a small tool in [`agent/`](agent/):
  - `agent/server.py` — opens one browser per trial and accepts commands (open, click x y, key, type, scroll, wait, screenshot). Every action is logged.
  - `agent/ctl.py` — the command-line tool the agent calls; each command returns a fresh 800×700 screenshot, which the agent looks at before choosing its next action. The agent only sees pixels, like a human.
  - `agent/make_prompt.py` — builds each trial's instructions: the fixed playtester prompt ([`AGENT_PROMPT.md`](AGENT_PROMPT.md)) plus the browser how-to.
  - `agent/collect.py` — pulls the three ratings out of every log.
- Games were played on the live URLs above (the same pages the human players used).
- 4 games × 2 versions × 5 independent trials = 40 sessions, run in an interleaved order (A and B alternating). No session saw any earlier gameplay or ratings.
- Every trial records three 1–10 ratings: Engagement, Functionality (pros & cons), Continue playing (total out of 30).
- **Logs:** `logs/<game>_<version>_trial<n>.md` holds each session's verbatim instructions, every numbered action with what the agent saw, and its full final answer. `action-logs/` holds the raw browser action log of each session.

### Human playtesting
- 6 players (not the author), none of whom had played either version before. They are identified only by anonymous IDs P01–P06.
- Every player plays both versions of all four games.
- For each game, 3 players were randomly assigned to play A first and 3 to play B first (`results/human_play_order.csv`, generated with `random.seed(20261211)`).
- Players open the site's start page, choose their player ID, and follow the "Version 1 → Version 2" links, which already apply their order.
- Same three 1–10 ratings as the AI.

## Reproducing the experiment

1. Open the hosted site (GitHub Pages of this repo), or run it locally:
   ```bash
   git clone <this repo>
   cd <repo>
   python3 -m http.server 8000
   # open http://localhost:8000/
   ```
2. **AI trials:** `pip install playwright && playwright install chromium`. For each trial, generate its instructions with `python3 agent/make_prompt.py "<Game>" <URL> <trial-id> <port>` and give them to a brand-new LLM agent session that has a shell (we used Claude agent sessions). The agent starts `agent/server.py`, plays through `agent/ctl.py`, and writes its log to `logs/`. Run 5 trials per version, then `python3 agent/collect.py` prints every trial's three ratings (stored in `results/ai_scores.csv`).
   - Without a shell-capable agent: paste the prompt from `AGENT_PROMPT.md` (with the URL) into any browsing agent (e.g. Claude in Chrome, ChatGPT agent), one new session per trial, and save the conversation.
3. **Human trials:** give each player an anonymous ID (P01–P06) and the start-page link. They play in the order shown and report their three scores per version.
4. Compute the mean of each rating for each game × version × rater type (AI vs human), and compare the B − A differences.
