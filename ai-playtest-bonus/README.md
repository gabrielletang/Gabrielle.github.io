# AI Agents as Playtesters — Bonus Project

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

**Independence:** the modifications were made with Claude (Anthropic). The A/B playtesting is done by a different agent (ChatGPT agent, OpenAI), started fresh for every trial.

## Experimental procedure

### AI playtesting
- Prompt: [`AGENT_PROMPT.md`](AGENT_PROMPT.md).
- 4 games × 2 versions × 5 independent trials = 40 sessions. Each trial is a brand-new agent session with no earlier gameplay or ratings.
- Every trial records three 1–10 ratings: Engagement, Functionality (pros & cons), Continue playing (total out of 30).
- Full conversation logs are in `logs/`.

### Human playtesting
- 6 players (not the author), none of whom had played either version before.
- Every player plays both versions of all four games.
- For each game, 3 players were randomly assigned to play A first and 3 to play B first (`human_assignment.csv`, generated with `random.seed(20261211)`).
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
2. **AI trials:** for each game and version, start a new agent session, paste the prompt from `AGENT_PROMPT.md` with the game's URL, save the log, and copy the three scores into the results sheet. Repeat 5 times per version.
3. **Human trials:** give each player a player ID (P1–P6) and the start-page link. They play in the order shown and report their three scores per version.
4. Compute the mean of each rating for each game × version × rater type (AI vs human), and compare the B − A differences.
