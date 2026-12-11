# Play log: gem-match_b_trial5

## (a) Playtester instructions (verbatim)

You are a playtester for a small web game. Your job is to judge the experience a human player would have.

Game: Gem Match
URL: https://gabrielletang.github.io/Gabrielle.github.io/ai-playtest-bonus/gem-match/b/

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
1. Start it: run `nohup python3 /home/claude/harness/server.py 9146 gem-match_b_trial5 > /tmp/gem-match_b_trial5.log 2>&1 &` then `sleep 4`.
2. Control it with `python3 /home/claude/harness/ctl.py 9146 <command>`:
   open URL | click X Y | key "ArrowLeft ArrowDown" | type TEXT | scroll DY | wait SECONDS | shot | quit
   Every command prints the path of a fresh 800x700 screenshot. Look at it with the Read tool before deciding your next action. Coordinates are pixels in that screenshot.
3. Interact ONLY through these commands and screenshots. Do not read the game's files, page source, or DOM, and do not use any other way to inspect the game.
4. When finished, run `python3 /home/claude/harness/ctl.py 9146 quit`.
5. Write a play log to /home/claude/logs/gem-match_b_trial5.md containing: (a) the full playtester instructions above, verbatim; (b) a numbered list of every action you took and what you saw after it; (c) your final answer, including the final block.
Then give your final answer (ending with the required block) as your reply.

## (b) Actions and observations

Colors: B=blue, G=green, P=purple, Y=yellow, R=red, O=orange. Rows counted from the top (r0), columns from the left (c0).

1. Started the server and opened the URL. Saw the "Gem Match" title, the tagline "Swap gems, line up three, trigger cascades.", and Score 0 / Moves 30 / Best 0. There is an 8x8 grid of glossy colored tiles, and only about 6 rows fit in the 700px view.
2. Clicked r2c2 (green). A white outline showed it was selected.
3. Clicked r3c2 (blue) below it, making blue-blue-blue in r2. The match cleared instantly. Score 120, Moves 29.
4. Waited 1.5s. Nothing animated; the new board was already in place.
5. Scrolled down 300px. Saw the bottom rows, the status text "Nice! Cascades scored points.", and a "New Board" button. Score is not visible at this scroll position.
6. Swapped r5c1 with r6c1 to make an orange row. It worked.
7. Swapped r5c5 with r6c5 to make a green row. It worked.
8. Swapped r4c4 with r4c5 to make a green column. It worked.
9. Swapped r3c3 with r3c4 to make an orange row. It worked.
10. Swapped r4c3 with r4c4 to make a red row. It worked.
11. Swapped r1c5 with r2c5 to make an orange row. It worked.
12. Swapped r1c4 with r2c4 to make a yellow row. It worked.
13. Scrolled up. Score 600, Moves 22, Best 600.
14. Tried an invalid swap, r0c0 with r0c1. The selection outline appeared on the first click, the swap was rejected, and Moves stayed at 22. The only feedback was the status line below the board ("No match — try another swap."), which I saw only after scrolling down. There was no shake or other visual cue on the tiles.
15. Scrolled down. Swapped r1c5 with r2c5 for a green row. It worked.
16. Swapped r2c6 with r2c7 for a red row. It worked.
17. Swapped r3c2 with r3c3 for a yellow column. It worked.
18. Swapped r3c2 with r4c2 for a purple row. It worked.
19. Swapped r1c5 with r2c5 for a green row. It worked.
20. Swapped r1c7 with r2c7 for an orange row. Scrolled up: Score 840, Moves 16. I noticed that a plain 3-match adds only about 30–40 points. The status text still said "Cascades" even when nothing seemed to cascade.
21. From the top view, swapped r3c4 with r3c5 for a blue/yellow column match. +30 (870, Moves 15).
22. Swapped r1c4 with r1c5 for a blue column. +30 (900, Moves 14).
23. Swapped r0c4 with r1c4 to make an orange column and a blue row at the same time. +240 (1140, Moves 13). This was the most satisfying move.
24. Swapped r0c5 with r0c6 for a yellow row. +30 (1170, Moves 12).
25. Swapped r2c4 with r2c5 for a green column. +40 (1210, Moves 11).
26. Swapped r1c2 with r2c2 for a red row. +30 (1240, Moves 10).
27. Swapped r4c3 with r4c4 for a purple column. +90 (1330, Moves 9).
28. Swapped r1c3 with r2c3 for a blue row. +30 (1360, Moves 8).
29. Swapped r0c6 with r0c7 for a purple column. +30 (1390, Moves 7).
30. Swapped r2c6 with r2c7 for a blue column. +30 (1420, Moves 6).
31. Swapped r1c3 with r1c4 for a yellow column. +30 (1450, Moves 5).
32. Swapped r2c6 with r2c7 for an orange row. +30 (1480, Moves 4).
33. Swapped r0c5 with r0c6 for a purple row. +30 (1510, Moves 3).
34. Swapped r4c3 with r4c4 for a green column. +30 (1540, Moves 2).
35. Swapped r2c3 with r2c4 for a red column. +30 (1570, Moves 1).
36. Swapped r1c4 with r2c4 for a purple row. +30 (1600, Moves 0).
37. Scrolled down. The status line read "Out of moves! Press New Board." There was no game-over overlay or summary screen. Best was 1600.
38. Quit the browser.

Notes: The controls (click one tile, then an adjacent one) are intuitive and the selection highlight is clear. Matches were easy to find on every turn, so there was little challenge. Clears happen instantly with no visible falling or clearing animation, so cascades are hard to see. The board is taller than the 800x700 viewport, so the score at the top and the status/feedback text at the bottom are never visible together. I hit no bugs: every legal swap worked and the illegal swap was correctly rejected without using a move.

## (c) Final answer

I played a full 30-move round of Gem Match and finished with 1600 points. Click-to-select then click-to-swap worked reliably, there is a clear selection outline, and the invalid swap was rejected without costing a move. The downsides:
- Clears and refills happen instantly with no visible animation, so cascades feel invisible.
- The status message always says "Cascades scored points", even for plain matches.
- At 800x700 you have to scroll back and forth between the score and the feedback text.
- The round ends with only a one-line status message.
- Matches are plentiful, so the round never felt challenging.

PLAY SUMMARY: I played a full 30-move round, making 29 valid matches and one deliberately invalid swap, and finished with 1600 points (best 1600). Most moves were simple 3-in-a-row swaps worth about 30 points each. One double match scored +240 and an early move scored +120. The round ended with a small "Out of moves! Press New Board." status line.
ENGAGEMENT: 5 | The core match-3 loop is pleasant and the tiles look polished, but with instant resolution, no animations and easy matches, it felt flat and repetitive.
FUNCTIONALITY: 7 | Swapping, invalid-move rejection, scoring and the move counter all worked without bugs, but feedback is weak (no animations, a generic status message, no end screen) and the board doesn't fit the viewport, so the score and the messages can't be seen together.
CONTINUE PLAYING: 4 | Nothing new opened up during the round and there was little challenge or spectacle, so I have little reason to start another board beyond beating my score.
