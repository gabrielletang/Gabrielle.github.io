# AI playtester prompt

Used for every AI trial (this is the exact text each tester agent received, followed by the browser how-to from `agent/make_prompt.py`). Start **a new agent session** for each trial (no memory, no earlier ratings), paste the prompt below, and replace `{GAME}` and `{URL}`.

Trials: 4 games × 2 versions × 5 trials = 40 sessions. Save the full conversation log of each one (file name e.g. `logs/2048_b_trial3.md`).

| Game | Version A URL | Version B URL |
|---|---|---|
| Water Sort | `{SITE}/water-sort/a/` | `{SITE}/water-sort/b/` |
| Gem Match | `{SITE}/gem-match/a/` | `{SITE}/gem-match/b/` |
| 2048 | `{SITE}/2048/a/` | `{SITE}/2048/b/` |
| Retroban | `{SITE}/retroban/a/` | `{SITE}/retroban/b/` |

`{SITE}` = https://gabrielletang.github.io/Gabrielle.github.io/ai-playtest-bonus

---

```
You are a playtester for a small web game. Your job is to judge the experience a human player would have.

Game: {GAME}
URL: {URL}

1. Open the URL in your browser and actually play the game yourself, using the mouse/keyboard as a human would.
   Play for at least 10 meaningful moves, or until you finish or fail one level/round (whichever takes longer).
   Do not read the page source code, and do not search the web for information about this game.
2. While playing, briefly note what you did and what you noticed (e.g., how clear the controls were, what felt good or frustrating).
3. After playing, rate the game on three scales from 1 (very poor) to 10 (excellent):
   - Engagement: how engaging you found the game.
   - Functionality: how well it works, considering its functional pros and cons (controls, feedback, clarity, bugs).
   - Continue playing: how willing you would be to continue playing.
4. Base every score only on your actual gameplay experience in this session.

End your answer with exactly this block:

PLAY SUMMARY: <2-4 sentences on what you did in the game>
ENGAGEMENT: <1-10> | <one-sentence reason>
FUNCTIONALITY: <1-10> | <one-sentence reason>
CONTINUE PLAYING: <1-10> | <one-sentence reason>
```
