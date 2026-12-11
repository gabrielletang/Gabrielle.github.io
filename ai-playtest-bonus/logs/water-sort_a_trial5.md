# Play log: water-sort_a_trial5

## (a) Playtester instructions (verbatim)

You are a playtester for a small web game. Your job is to judge the experience a human player would have.

Game: Water Sort
URL: https://gabrielletang.github.io/Gabrielle.github.io/ai-playtest-bonus/water-sort/a/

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

## (b) Actions

1. Started browser, opened URL -> Title overlay "WATER SORT" with clear rules (tap tube, tap another; same colour or empty; every deal verified solvable), "No record yet", START button; Mute/Home/English buttons below.
2. Clicked START -> Level 1: 5 tubes (cap 4). T1 yellow/yellow/blue/blue (bottom->top), T2 red/red/yellow/yellow, T3 blue/red/blue/red, T4 and T5 empty. Level/Moves/Best counters; Undo and Restart greyed out.
3. Clicked T1 -> tube lifts slightly with light outline (clear selection feedback).
4. Clicked T4 -> both blues poured into T4. Moves 1. Undo/Restart now active. Pour appeared instant in screenshot.
5. Clicked T3 (selected), then T1 (yellow top; invalid pour of red) -> nothing happened, T3 stayed selected, no shake/message visible. Silent rejection.
6. Clicked T5 -> red poured from T3 into T5. Moves 2.
7. Clicked UNDO -> red returned to T3, Moves back to 1. Undo works.
8. T2 -> T1: two yellows poured; T1 full yellow gets a green outline (completed). Moves 2.
9. T3 -> T5 (red), T3 -> T4 (blue). Moves 4.
10. T3 -> T5 (red), T3 -> T4 (blue): T4 full blue with green outline, T3 empty. Moves 6.
11. T2 -> T5 (red x2) -> "CLEARED!" overlay, 3 stars, "Level 1 cleared in 7 moves", NEW RECORD badge, Best: 7, NEXT LEVEL / SHARE SCORE.
12. Clicked NEXT LEVEL -> returned to the title overlay again, which says "No record yet - clear a level!" despite having just set a record (inconsistent text). Level 2 board visible blurred behind.
13. Clicked START -> Level 2: 6 tubes, 4 colours. T1 Y/R/B/Y, T2 B/B/R/R, T3 G/G/Y/B, T4 G/G/Y/R, T5/T6 empty. Best shows "-" (per-level best).
14. Moves 1-4: T1->T5 (yellow), T1->T6 (blue), T3->T6 (blue), T3->T5 (yellow). All worked; Moves 4.
15. Moves 5-7: T4->T1 (red), T4->T5 (yellow), T4->T3 (green, T3 completes with green outline). Moves 7.
16. Moves 8-10: T1->T4 (red x2), T1->T5 (yellow; completes), T2->T4 (red; completes). Moves 10.
17. Move 11: T2->T6 (blue) -> "CLEARED!" 3 stars, Level 2 in 11 moves, NEW RECORD, Best: 11.
18. Clicked NEXT LEVEL -> again the title screen with "No record yet" text; Level 3 (5 colours, 7 tubes) visible behind. Confirmed repeated behaviour.
19. Quit browser.

## (c) Final answer

Controls are simple and responsive: tap to select (tube lifts and gets an outline), tap to pour, and completed tubes get a green outline. Undo worked and properly reverted the move counter. Frustrations: invalid pours are rejected silently with no visible shake or message; pours looked instant with no visible pour animation in my screenshots; and every "Next Level" drops you back to the title screen, which wrongly says "No record yet - clear a level!" right after a "NEW RECORD" banner. Levels 1-2 were very easy (solved optimally-ish on first try), so challenge was low so far, though Level 3 adds a fifth colour.

PLAY SUMMARY: I played two full levels (7 moves for Level 1, 11 moves for Level 2, 18 successful pours total), also testing an invalid pour and the Undo button. Both levels were cleared with 3 stars and "New record" banners, and I peeked at Level 3 (5 colours) via Next Level.
ENGAGEMENT: 6 | The sort-and-pour loop is satisfying with clean visuals and star/record rewards, but the first two levels were trivially easy.
FUNCTIONALITY: 7 | Selection, pouring, completion highlighting and undo all worked reliably, but invalid moves give no feedback and Next Level oddly returns to a title screen that claims "No record yet" right after a record.
CONTINUE PLAYING: 6 | I'd play a few more levels to see if difficulty ramps up, but the extra Start click between levels and low early challenge dampen the pull.
