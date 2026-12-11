# Play log: water-sort_a_trial1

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

=== HOW YOUR BROWSER WORKS (technical setup only) ===
Your browser is a real Chromium window controlled through the shell. It sees only pixels, like a human.
1. Start it: run `nohup python3 /home/claude/harness/server.py 9101 water-sort_a_trial1 > /tmp/water-sort_a_trial1.log 2>&1 &` then `sleep 4`.
2. Control it with `python3 /home/claude/harness/ctl.py 9101 <command>`:
   open URL | click X Y | key "ArrowLeft ArrowDown" | type TEXT | scroll DY | wait SECONDS | shot | quit
   Every command prints the path of a fresh 800x700 screenshot. Look at it with the Read tool before deciding your next action. Coordinates are pixels in that screenshot.
3. Interact ONLY through these commands and screenshots. Do not read the game's files, page source, or DOM, and do not use any other way to inspect the game.
4. When finished, run `python3 /home/claude/harness/ctl.py 9101 quit`.
5. Write a play log to /home/claude/logs/water-sort_a_trial1.md containing: (a) the full playtester instructions above, verbatim; (b) a numbered list of every action you took and what you saw after it; (c) your final answer, including the final block.
Then give your final answer (ending with the required block) as your reply.

## (b) Actions and observations

Tubes are read bottom to top; capacity is 4 units.

1. Started the browser and opened the URL. I saw a title overlay ("WATER SORT"), short rules (tap a tube, then another; same colour or empty only; every deal verified solvable), "No record yet", and a START button. Mute, Home and English buttons were below.
2. Clicked START. Level 1 appeared with 5 tubes: T1 R,R,B,B; T2 R,Y,R,B; T3 Y,Y,B,Y; T4 and T5 empty. The HUD showed Level 1, Moves 0 and Best "—". Undo and Restart were greyed out.
3. Clicked T1. The tube lifted slightly and got a light outline, which was clear selection feedback.
4. Clicked T4. Both blue units poured into T4 and Moves went to 1. Undo and Restart became active.
5. Clicked T2 (blue on top), then T3 (yellow on top), to test an invalid move. Nothing poured and Moves stayed at 1. T2 stayed selected (lifted). I saw no message or visible shake, so the rejection was silent.
6. Clicked T4 while T2 was still selected. The blue poured into T4 and Moves went to 2.
7. T2 to T1 (red onto red). Worked; T1 now had 3 red.
8. T3 to T5 (yellow into empty). Worked; Moves 4.
9. Clicked UNDO. The yellow went back to T3 and Moves dropped to 3. Undo works and also takes the move back off the count.
10. T3 to T2 (yellow onto yellow). Worked.
11. T3 to T4 (blue). T4 filled with 4 blue and got a green outline to show it was complete. Moves 5.
12. T2 to T3 (2 yellow). T3 filled with 4 yellow and got a green outline. Moves 6.
13. T2 to T1 (red). T1 filled with 4 red. A "CLEARED!" panel appeared with 3 stars, "Level 1 cleared in 7 moves", a "NEW RECORD!" badge, "Best: 7", and NEXT LEVEL and SHARE SCORE buttons.
14. Clicked NEXT LEVEL. The full intro/title overlay came back, and it still said "No record yet — clear a level!" even though I had just set a record. This is confusing and an extra click every level.
15. Clicked START. Level 2 had 6 tubes and 4 colours: T1 R,G,G,B; T2 R,Y,G,Y; T3 B,B,Y,G; T4 Y,B,R,R; T5 and T6 empty. Best showed "—", which looks like a per-level best.
16. T1 to T5 (blue). Worked.
17. T4 to T6 (2 red). Worked.
18. T4 to T5 (blue). Worked; T5 had 2 blue.
19. T2 to T4 (yellow onto yellow). Worked; Moves 4. The board matched my plan.
20. T3 to T1 (green). T1 became R,G,G,G (full).
21. T3 to T4 (yellow). Worked.
22. T3 to T5 (2 blue). T5 was complete with a green outline and T3 was empty. Moves 7.
23. T2 to T3 (green). Worked.
24. T1 to T3 (3 green). T3 was complete (green outline).
25. T2 to T4 (yellow). T4 was complete. Moves 10. The board was 3 tubes complete, with T1 holding 1 red, T2 holding 1 red and T6 holding 2 red.
26. T2 to T6 (red). Worked.
27. T1 to T6 (red). T6 was complete. "CLEARED!" appeared with 3 stars, "Level 2 cleared in 12 moves", "NEW RECORD!" and "Best: 12".
28. Clicked NEXT LEVEL. The intro overlay with "No record yet" appeared again. Behind it, level 3 had 5 colours and 7 tubes.
29. Quit the browser.

## (c) Final answer

I played Water Sort and cleared Levels 1 and 2. That was 19 counted moves in total, plus one invalid attempt and one undo.

**What worked well**
- Tap-to-select, then tap-to-pour, is easy to pick up.
- The selected tube lifts, which is clear.
- Pours are instant and correct, including pouring several same-colour units at once.
- Undo works.
- Finished tubes get a green outline, which feels satisfying.
- The clear screen shows stars, the move count and the record.
- The puzzles get slightly harder from level 1 to level 2.

**What was frustrating or odd**
- An invalid pour gives no visible feedback. The source tube just stays selected.
- After "Next Level", the intro overlay comes back every time and still says "No record yet — clear a level!" right after I set records. It looks like a bug and adds an extra click.
- Undo takes the move back off the move counter, so the record can be lowered by undoing.
- The first two levels are very easy, so the challenge had not started yet.

PLAY SUMMARY: I started the game and solved Level 1 in 7 moves, testing an invalid pour (silently rejected) and the Undo button (worked and took the move off the counter) along the way. I then solved Level 2 (4 colours, 6 tubes) in 12 moves, getting 3 stars and a "new record" both times. Each time I clicked Next Level, the intro overlay came back and wrongly said "No record yet".
ENGAGEMENT: 6 | Sorting the colours and seeing tubes complete is satisfying, but the first two levels were trivially easy and had no real challenge yet.
FUNCTIONALITY: 7 | Controls, pouring, undo and completion feedback all worked reliably, but invalid moves give no feedback and the intro overlay keeps coming back between levels with a wrong "No record yet" message.
CONTINUE PLAYING: 6 | Level 3 looked harder and I'd try a few more, but the repeated intro screen and the familiar formula limit how long I'd keep going.
