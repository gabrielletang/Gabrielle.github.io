# Play log: gem-match_b_trial1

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
1. Start it: run `nohup python3 /home/claude/harness/server.py 9114 gem-match_b_trial1 > /tmp/gem-match_b_trial1.log 2>&1 &` then `sleep 4`.
2. Control it with `python3 /home/claude/harness/ctl.py 9114 <command>`:
   open URL | click X Y | key "ArrowLeft ArrowDown" | type TEXT | scroll DY | wait SECONDS | shot | quit
   Every command prints the path of a fresh 800x700 screenshot. Look at it with the Read tool before deciding your next action. Coordinates are pixels in that screenshot.
3. Interact ONLY through these commands and screenshots. Do not read the game's files, page source, or DOM, and do not use any other way to inspect the game.
4. When finished, run `python3 /home/claude/harness/ctl.py 9114 quit`.
5. Write a play log to /home/claude/logs/gem-match_b_trial1.md containing: (a) the full playtester instructions above, verbatim; (b) a numbered list of every action you took and what you saw after it; (c) your final answer, including the final block.
Then give your final answer (ending with the required block) as your reply.

## (b) Actions and observations

1. Started browser server, opened URL. Saw "Gem Match" title, subtitle "Swap gems, line up three, trigger cascades.", Score 0 / Moves 30 / Best 0, and an 8x8 grid of rounded colored tiles (yellow, blue, green, orange, purple, red). Only ~6 rows fit in the 700px viewport.
2. Clicked row1 col3 (blue). A white outline highlighted the selected tile - clear selection feedback.
3. Clicked row2 col3 (yellow) to swap vertically, forming three yellows in row 1. Swap worked; after waiting 1.5s, Score 30, Moves 29, Best 30. Board refilled; no visible fall animation in my screenshots.
4. Scrolled down 300px to see the full board. Board is 8x8; below it a status line "Nice! Cascades scored points." and a "New Board" button. Status text is below the fold when viewing the top of the board.
5. Clicked r5c2 (yellow) then r5c3 (purple) to make a vertical purple line in column 2. Match registered.
6. Scrolled up 170px to a view showing scores plus nearly the whole board (best working view). Score 70, Moves 28.
7. Swapped r4c5 (yellow) with r5c5 (orange) for a 4-yellow horizontal line. Big cascade: Score 290, Moves 27.
8. Swapped r8c6 (green) with r7c6 (yellow) for three greens in row 7. Cascade: Score 500, Moves 26.
9. Swapped r3c6 (red) with r3c7 (orange) for three oranges. Score 530, Moves 25 (+30 for a plain 3-match).
10. Swapped r2c5 (blue) with r3c5 (yellow) for three blues. Score 560, Moves 24.
11. Deliberately tried an invalid swap (r1c1 purple with r1c2 orange). Tiles snapped back; Moves stayed 24. No visible feedback in the top view.
12. Scrolled down to check: status text read "No match - try another swap." Feedback exists but is off-screen when looking at the board top.
13. Scrolled back up; swapped r1c6 (orange) with r2c6 (red) for three reds in row 1. Score 590, Moves 23.
14. Swapped r2c1 (green) with r3c1 (orange) for three greens in row 3. Score 620, Moves 22.
15. Swapped r1c3 (yellow) with r1c4 (orange) creating a double match (OOO and YYY). Score 680, Moves 21.
16. Swapped r2c3 (yellow) with r3c3 (purple) for three yellows. Score 710, Moves 20.
17. Swapped r1c4 (blue) with r2c4 (orange) for a 4-orange line. Cascade: Score 960, Moves 19.
18. Swapped r2c7 (yellow) with r2c8 (orange) for three oranges. Score 990, Moves 18.
19. Swapped r2c7 (blue) with r3c7 (red) for three reds. Score 1020, Moves 17.
20. Swapped r1c6 (yellow) with r2c6 (purple) for three yellows. Score 1050, Moves 16.
21. Swapped r1c3 (blue) with r2c3 (purple) for three blues. Score 1080, Moves 15.
22. Swapped r1c4 (green) with r1c5 (yellow) for three yellows. Score 1110, Moves 14.
23. Swapped r2c5 (blue) with r2c6 (purple) for three purples. Score 1140, Moves 13.
24. Swapped r2c6 (blue) with r2c7 (green) for three greens. Score 1170, Moves 12.
25. Swapped r4c4 (red) with r4c5 (purple) for a vertical purple line in column 4. Score 1200, Moves 11.
26. Swapped r4c7 (green) with r5c7 (red) for three reds in row 4. Score 1230, Moves 10.
27. Swapped r5c4 (green) with r5c5 (orange) for three greens. Score 1260, Moves 9.
28. Swapped r2c3 (red) with r2c4 (purple) for three reds. Score 1350 (small cascade), Moves 8.
29. Swapped r1c4 (purple) with r1c5 (yellow) for three yellows. Score 1380, Moves 7.
30. Swapped r7c3 (red) with r7c4 (purple) in the lower half, three reds. Score 1410, Moves 6.
31. Swapped r6c8 (red) with r7c8 (green) for three greens. Score 1500, Moves 5.
32. Swapped r6c7 (blue) with r6c8 (yellow) for three yellows. Score 1590, Moves 4.
33. Swapped r1c6 (red) with r1c7 (green) for three greens. Score 1620, Moves 3.
34. Swapped r2c6 (blue) with r3c6 (red) for three reds. Score 1710, Moves 2.
35. Swapped r1c5 (purple) with r2c5 (green) for three purples. Score 1740, Moves 1.
36. Swapped r1c7 (green) with r2c7 (purple) for a 4-green line. Score 1780, Moves 0.
37. Scrolled down: status "Out of moves! Press New Board." Round over at 1780.
38. Tried clicking two tiles after game over: nothing happened (board correctly locked).
39. Clicked "New Board": Score 0, Moves 30, fresh board, Best kept at 1780.
40. Quit browser.

Notes: Click-to-select then click-adjacent-to-swap is intuitive with a clear highlight. Score/moves update reliably, invalid swaps don't cost a move, cascades give satisfying jumps. Downsides: I couldn't see any swap/fall/clear animation in screenshots (changes looked instant), no special gems for 4-matches, no hint system, no target/goal beyond high score, and the status message sits below the fold on an 800x700 window so the board doesn't fit fully in view alongside scores.

## (c) Final answer

I played a full 30-move round of Gem Match, ending with a score of 1780 (Best 1780). Controls (click a gem, then click a neighbor) were clear, with a visible selection outline. Every valid swap scored correctly. Invalid swaps were rejected without costing a move. Game over locked the board, and New Board reset cleanly while keeping the best score. The weak points: changes looked instant, with no visible fall or clear animation. Matching 4 gave no special gems or bonuses beyond cascade points. There was no goal other than a score. Also, the status line and the bottom row sit below the fold on an 800x700 view.

PLAY SUMMARY: I played one complete 30-move round: 29 valid swaps plus one deliberate invalid swap. I made horizontal and vertical 3- and 4-matches and one double match, and several of them set off large cascades. I finished with 1780 points, checked that the board locks at "Out of moves!", and started a New Board, which kept the best score.
ENGAGEMENT: 6 | Cascades that jumped the score by 200+ were satisfying, but with no special gems, goals or levels it got repetitive by the end of the round.
FUNCTIONALITY: 8 | Selection, swapping, invalid-swap rejection, scoring, game over and reset all worked without bugs, though the status feedback sits below the fold and I saw no movement animation.
CONTINUE PLAYING: 5 | It is pleasant and works well, but beating my own high score is the only reason to play another round.
