# Playtest log: water-sort_a_trial3

## (a) Playtester instructions (verbatim)

```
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

=== HOW YOUR BROWSER WORKS (technical setup only) ===
Your browser is a real Chromium window controlled through the shell. It sees only pixels, like a human.
1. Start it: run `nohup python3 /home/claude/harness/server.py 9127 water-sort_a_trial3 > /tmp/water-sort_a_trial3.log 2>&1 &` then `sleep 4`.
2. Control it with `python3 /home/claude/harness/ctl.py 9127 <command>`:
   open URL | click X Y | key "ArrowLeft ArrowDown" | type TEXT | scroll DY | wait SECONDS | shot | quit
   Every command prints the path of a fresh 800x700 screenshot. Look at it with the Read tool before deciding your next action. Coordinates are pixels in that screenshot.
3. Interact ONLY through these commands and screenshots. Do not read the game's files, page source, or DOM, and do not use any other way to inspect the game.
4. When finished, run `python3 /home/claude/harness/ctl.py 9127 quit`.
5. Write a play log to /home/claude/logs/water-sort_a_trial3.md containing: (a) the full playtester instructions above, verbatim; (b) a numbered list of every action you took and what you saw after it; (c) your final answer, including the final block.
Then give your final answer (ending with the required block) as your reply.
```

---

## (b) Action log

1. Started browser server and opened the URL. Saw a start overlay: "WATER SORT - Tap a tube, then tap another to pour. You can only pour onto the same colour or into an empty tube. Every deal is verified solvable. No record yet." with START button; blurred board behind.
2. Clicked START. Level 1 board: 5 tubes (4 units each). T1 (top->bottom) Blue,Red,Red,Yellow; T2 Yellow,Red,Blue,Blue; T3 Yellow,Blue,Yellow,Red; T4,T5 empty. HUD: Level 1, Moves 0, Best -. Undo/Restart greyed out.
3. Clicked T1. Tube lifted slightly with a lighter outline (clear selection feedback).
4. Clicked T4. Blue poured into T4. Moves 1. Undo/Restart became active.
5. Clicked T2 (yellow top), then T1 (red top) - deliberate invalid pour. Nothing poured, move counter stayed 1, T2 stayed selected/lifted. No explicit error message or shake visible in screenshot.
6. Clicked T5 with T2 still selected. Yellow poured into T5. Moves 2.
7. Clicked UNDO. Yellow returned to T2, Moves back to 1. Undo works and decrements move count.
8. Redid T2->T5 (Moves 2), then T3->T5: yellow stacked, T5 has 2 yellow. Moves 3.
9. T2->T1 (red onto red; T1 full: R,R,R,Y), then T3->T2 (blue onto blue). Moves 5.
10. T4->T2 (blue completes T2, which gets a green outline), T3->T5 (yellow x3). Moves 7. T3 left with single red.
11. T1->T3 (3 reds poured at once onto red -> red complete), T1->T5 (yellow complete). Waited 1.5s.
12. "CLEARED!" overlay with 3 stars: "Level 1 cleared in 9 moves", "NEW RECORD!", "Best: 9", buttons NEXT LEVEL / SHARE SCORE.
13. Clicked NEXT LEVEL. The START overlay appeared again, saying "No record yet - clear a level!" despite having just set a record (slightly confusing; seems per-level). Board widened to 6 tubes.
14. Clicked START. Level 2: T1 Y,R,G,B; T2 Y,Y,R,R; T3 R,B,B,B; T4 G,G,G,Y; T5,T6 empty.
15. T2->T5 (2 yellows moved together), T1->T5 (yellow x3). Moves 2.
16. T1->T2 (red), T3->T2 (red; T2 completes with green outline). Moves 4.
17. T1->T6 (green), T4->T6 (3 greens; T6 completes). Moves 6.
18. T1->T3 (blue completes), T4->T5 (yellow completes). Waited 1.5s.
19. "CLEARED!" 3 stars, "Level 2 cleared in 8 moves", NEW RECORD, Best 8.
20. Quit browser.

---

## (c) Final answer

Notes while playing: Controls are instantly understandable (tap source, tap destination), with a clean lifted-tube selection indicator, a green outline on completed tubes, multi-unit pours of matching colours, a working Undo, and a satisfying 3-star clear screen. Invalid pours are silently ignored (the source stays selected) - fine, but a shake or flash would make it clearer. Between levels the intro overlay reappears and says "No record yet" right after a record was shown, which is a little confusing and adds an extra click. The first two levels were very easy (few colours, two spare tubes), so there was little challenge yet; no bugs or mis-registered clicks.

PLAY SUMMARY: I started the game, solved Level 1 (3 colours, 5 tubes) in 9 moves, along the way testing an invalid pour (correctly rejected) and the Undo button (correctly reverted and decremented the move count). I then advanced to Level 2 (4 colours, 6 tubes) and cleared it in 8 moves, earning 3 stars and a new record on both levels.
ENGAGEMENT: 6 | The pour-and-sort loop is pleasant and the completion feedback is satisfying, but the first two levels were trivially easy so there was little tension yet.
FUNCTIONALITY: 8 | Selection, pouring, multi-unit pours, undo, move counter and level-clear flow all worked flawlessly, with minor nits being no feedback on invalid pours and a confusing "No record yet" intro screen reappearing between levels.
CONTINUE PLAYING: 6 | I'd play a few more levels to see if difficulty ramps up, but the opening levels gave limited reason to keep going.
