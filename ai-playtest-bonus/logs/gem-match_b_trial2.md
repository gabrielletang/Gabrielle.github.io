# Play log: gem-match_b_trial2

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
1. Start it: run `nohup python3 /home/claude/harness/server.py 9122 gem-match_b_trial2 > /tmp/gem-match_b_trial2.log 2>&1 &` then `sleep 4`.
2. Control it with `python3 /home/claude/harness/ctl.py 9122 <command>`:
   open URL | click X Y | key "ArrowLeft ArrowDown" | type TEXT | scroll DY | wait SECONDS | shot | quit
   Every command prints the path of a fresh 800x700 screenshot. Look at it with the Read tool before deciding your next action. Coordinates are pixels in that screenshot.
3. Interact ONLY through these commands and screenshots. Do not read the game's files, page source, or DOM, and do not use any other way to inspect the game.
4. When finished, run `python3 /home/claude/harness/ctl.py 9122 quit`.
5. Write a play log to /home/claude/logs/gem-match_b_trial2.md containing: (a) the full playtester instructions above, verbatim; (b) a numbered list of every action you took and what you saw after it; (c) your final answer, including the final block.
Then give your final answer (ending with the required block) as your reply.

## (b) Actions

Coordinates in "scrolled view" (page scrolled 200px down so the whole 8x8 board fits): columns x=127..673 step 78, rows y=75..621 step 78.

1. Started the browser and opened the URL. I saw the title "Gem Match", the tagline "Swap gems, line up three, trigger cascades.", panels for Score 0, Moves 30 and Best 0, and a board of 6 gem colours. Only the top 6 rows were visible.
2. Scrolled down 200px. The full 8x8 board was visible, with the hint "Swap adjacent gems to match three or more." below it. The score panels were now off-screen.
3. Clicked the top-left blue gem. It got a clear white outline as the selection marker.
4. Clicked the orange gem below it. Orange made 3 in a row in row 0, the gems cleared and refilled, and the status said "Nice! Cascades scored points." There was no visible animation in the screenshots; the change looked instant.
5. Move 2: swapped r2c4 with r3c4 for a green 3-in-a-row in row 3. It matched.
6. Scrolled up to see the score: 60, Moves 28, Best 60. Scrolled back down.
7. Move 3: swapped r3c1 with r4c1 for an orange row of 3 in row 3. It matched.
8. Move 4: swapped r4c3 with r4c4 for a vertical red line in col 3. It matched.
9. Move 5: swapped r3c6 with r4c6 for an orange row of 3 in row 4. It matched, and the large change to the board suggested a cascade.
10. Deliberate invalid swap of r0c3 and r0c4 (purple and blue). The status said "No match — try another swap." and the gems stayed in place. Later checks showed this did not cost a move.
11. Move 6: swapped r3c6 with r3c7 for a vertical red line in col 7. It matched, with a cascade in the right column.
12. Move 7: swapped r5c6 with r5c7 for a vertical yellow line in col 6. It matched.
13. Scrolled up: Score 430, Moves 23. This confirmed the invalid swap had not used a move. Scrolled back down.
14. Move 8: swapped r4c4 with r5c4 for a purple row of 3. It matched.
15. Move 9: swapped r4c4 with r4c5 for a red row of 3 in row 4. It matched.
16. Move 10: swapped r0c6 with r0c7 for a vertical blue line in col 6. It matched.
17. Move 11: swapped r4c5 with r5c5 for a green row of 3 in row 4. It matched.
18. Move 12: swapped r0c2 with r0c3 for a red row of 3 at the top. It matched.
19. Move 13: swapped r2c0 with r3c0 for a vertical blue line in col 0. It matched.
20. Move 14: swapped r2c1 with r2c2 for a vertical yellow line in col 2. It matched.
21. Move 15: swapped r3c1 with r3c2 for a vertical purple line in col 2. It matched.
22. Move 16: swapped r0c3 with r1c3 for a yellow row of 3 in row 1. It matched.
23. Move 17: swapped r4c5 with r4c6 for a yellow row of 3 in row 4. It matched.
24. Move 18: swapped r3c2 with r3c3 for a green row of 3 in row 3. It matched.
25. Move 19: swapped r0c7 with r1c7 for a red row of 3 in row 1. It matched.
26. Move 20: swapped r0c4 with r1c4 for a blue row of 3 in row 0. It matched.
27. Move 21: swapped r2c2 with r2c3 for a vertical blue line in col 2. It matched.
28. Move 22: swapped r1c5 with r2c5 for a green row of 3 in row 2. It matched.
29. Move 23: swapped r4c0 with r4c1 for a vertical yellow line in col 1. It matched.
30. Move 24: swapped r0c3 with r1c3 for a row of 4 purples. It matched. Scrolled up: Score 1370, Moves 6. The Moves panel had a highlighted border, which looked like a low-moves warning.
31. Move 25: swapped r6c1 with r6c2 for a vertical red line in col 1. It matched.
32. Move 26: swapped r7c4 with r7c5 for a blue row of 3 in the bottom row. It matched.
33. Move 27: swapped r3c3 with r4c3 for a row of 4 purples in row 3. It matched.
34. Move 28: swapped r0c3 with r0c4 for a blue row of 3 in row 0. It matched.
35. Move 29: swapped r1c6 with r1c7 for a blue row of 3 in row 1. It matched.
36. Move 30: swapped r1c4 with r2c4 for a yellow row of 3 in row 1. It matched. The status changed to "Out of moves! Press New Board."
37. Scrolled up: final Score 1930, Moves 0, Best 1930. There was no game-over overlay or summary, only the small status line.
38. Scrolled down and found the "New Board" button below the status line.
39. Tried to select and swap two gems after the game ended. Nothing happened, so the board was correctly locked.
40. Clicked New Board and scrolled up. I saw a fresh board with Score 0, Moves 30 and Best still 1930, so the best score was kept.
41. Closed the browser.

## (c) Final answer

I played one full round of Gem Match: 30 moves, plus 1 invalid test swap. The final score was 1930.

**What I noticed**
- **Controls:** Click one gem and then a neighbour to swap. The white selection outline is clear and the controls are easy to understand.
- **Feedback:**
  - A valid swap clears, refills and cascades right away, and the status says "Nice! Cascades scored points."
  - An invalid swap shows "No match — try another swap." and does not cost a move, which is forgiving.
- **Visuals:** The candy-like gems look good and the colours are easy to tell apart.
- **Moves warning:** The Moves panel gets a highlighted border when moves run low.
- **End of round:** Input is locked after the last move. New Board resets the round and keeps the best score.

**Weaknesses**
- **Board too tall:** At this window size the 8x8 board doesn't fit with the score panel. I had to scroll up and down to see my score, and the New Board button is hidden below the fold.
- **Little visual feedback:**
  - In my screenshots, matches and cascades resolved instantly with no visible animation.
  - There were no score pop-ups or combo indicators, so it was hard to tell how many points a move earned or when a cascade happened.
- **Weak ending:** The end of the round is just a small text line. There is no summary screen or celebration.
- **Repetitive:** I saw no special gems, even after two 4-in-a-row matches, and no hint system or goal beyond beating the best score. After about 15 moves it felt repetitive.
- **Bottom rows went stale:** The bottom two rows rarely changed, because most matches happened higher up.

PLAY SUMMARY: I played a full 30-move round of Gem Match, making horizontal and vertical 3-matches and two 4-matches, many of which set off cascades, and finished with 1930 points. I also tested an invalid swap, which was rejected with a message and did not cost a move. I checked that the board locks at 0 moves, and that New Board resets the round and keeps the best score.
ENGAGEMENT: 5 | The basic match-3 loop works and cascades feel good, but with no special gems, animations, score pop-ups or goals it got repetitive quickly.
FUNCTIONALITY: 7 | Selection, swapping, invalid-swap handling, move counting, game-over lock and reset all worked without bugs, but the board needs scrolling to see the score and the New Board button, and matches give almost no visual feedback.
CONTINUE PLAYING: 4 | Beating the best score gives a little reason to play another board, but the lack of variety and a weak ending don't pull me back for more than a round or two.
