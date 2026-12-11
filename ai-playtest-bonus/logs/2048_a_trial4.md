# Play log: 2048_a_trial4

## (a) Playtester instructions (verbatim)

You are a playtester for a small web game. Your job is to judge the experience a human player would have.

Game: 2048
URL: https://gabrielletang.github.io/Gabrielle.github.io/ai-playtest-bonus/2048/a/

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

## (b) Actions and observations

1. Started browser, opened URL. Saw title "2048 by HANAZAR", six stat boxes (Score, Best·All, Moves, Pts/Move, Play Time, Win Moves), Undo (Z) / Watch AI / New Game buttons, 3x3/4x4/5x5 size selector (4x4 active). The board was mostly below the fold at 800x700.
2. Scrolled down 350px. Saw the 4x4 board with two 2-tiles and a "How to play" line (arrow keys or swipe).
3. ArrowDown: tiles slid, a new 2 spawned. Arrow keys did not scroll the page (good).
4. ArrowLeft: two 2s merged into a 4. Merge colors are clear.
5. ArrowDown: tiles moved, new 2 spawned.
6. ArrowLeft: bottom row 4,2,2.
7. ArrowLeft: 2+2 merged; bottom row 4,4.
8. ArrowLeft: 4+4 merged into an 8 (orange) in the bottom-left corner.
9. ArrowDown: column shift, new tile.
10. ArrowLeft: tiles packed left.
11. ArrowDown: bottom row 8,2,4.
12. ArrowLeft: left column 2,4,4,8.
13. ArrowDown: 4+4 made 8; left column 2,2,8,8.
14. ArrowDown: 8+8 made 16 in the corner, 2+2 made 4.
15. ArrowLeft, ArrowDown, ArrowLeft, ArrowLeft: 4+4 made an 8 above the 16.
16. Scrolled up: Score 64, Best 64, Moves 16, Pts/Move 4, Play time 00:54. Stats update live.
17. Pressed Z (undo): Score went to 56, Moves 15, board went back one step. The Undo button greyed out and its "(Z)" label disappeared, so only one undo is allowed.
18. Scrolled down, then ArrowLeft, ArrowDown: board had 16 in the corner, column 4/8/16.
19. ArrowLeft: bottom row 16,2,8.
20. Six-move batch Down/Left: column 8,8,16.
21. ArrowDown x2: 8+8 made 16, then 16+16 made 32 in the corner.
22. Eight-move batch (one Right mixed in): bottom row 32,16,4,2.
23. Eight-move batch Left/Down: left column 4,16,32.
24. Eight-move batch: left column 8,16,32; bottom row 32,16,8,4.
25. Ten-move batch: 64 tile (dark red, white text) formed in the corner.
26. Twelve-move batch: a Right move knocked the 64 out of the corner (my mistake).
27. Ten more Left/Down presses: nothing moved. No feedback for invalid moves, which is standard.
28. ArrowRight: board unstuck.
29. Eight Down/Right moves: 128 (yellow) formed in the bottom-right corner.
30. Twelve Down/Right moves: 128 still in the corner, 16s building.
31. Fourteen-move batch: a Left move pulled 128 out of the corner.
32. Twelve-move batch: board stuck on Down/Right.
33. Left, Down, Right, Down: board unstuck, 32 next to the 128.
34. Ten-move batch: two 32s and two 8s on the board.
35. Twelve-move batch: board filling up (three empty cells).
36. ArrowRight: 2+2 and 8+8 merged.
37. ArrowRight x2: 16+16 made 32, then 32+32 made 64.
38. Fifteen-move batch: two 64s and a 128 on the board, messy layout.
39. Fifteen-move batch: two 64s stacked in one column.
40. ArrowDown: 64+64 made a second 128, and 16+16 made 32.
41. Fifteen-move batch: the two 128s merged into 256.
42. Twenty-move batch: 256 in the middle, board half full.
43. Twenty-move batch: board almost full (256, 64, two 32s).
44. Twenty-move batch: "Game over" overlay with a "Try again" button. The overlay is fully opaque, so I could not see my final board. Undo was greyed out.
45. Scrolled up: final Score 2452, Best 2452, Moves 208, Pts/Move 11, Play time 03:29, Win Moves "—".
46. Scrolled down, clicked "Try again": a fresh board with a 4 and a 2. Restart works.
47. Quit browser.

Not tested: Watch AI, 3x3/5x5 modes, swipe input.

## (c) Final answer

I played one full game on 4x4 with the arrow keys, keeping big tiles in a corner. Most of it was in batches, with a screenshot after each batch. Controls were instant and reliable. Merges were correct, tile colors clearly showed tile value, and the stats panel updated live. Undo (Z) worked but allows only one step.

Friction points:
- At an 800x700 viewport the board sits below the stats and buttons, so I had to scroll to see the board and scroll back to see the score. There is no small in-board score.
- The Game over overlay is fully opaque and hides the final board.
- There is no feedback when a move does nothing.
- The extra stats (Pts/Move, Win Moves, Play Time) and the Watch AI / board-size options add some replay interest.

The run ended at 256 as the highest tile, with score 2452 after 208 moves in 3:29. "Try again" restarted cleanly.

PLAY SUMMARY: I played a full 4x4 game with the arrow keys, using a corner strategy and checking screenshots after each move or batch. I built tiles up to 256, tested single-step Undo with the Z key and checked the live stats, and ended at "Game over" with score 2452 after 208 moves. Then I used "Try again" to confirm the restart works.
ENGAGEMENT: 7 | It is classic 2048 with satisfying merges, clear tile colors and extra stats, but it brings little that is new beyond the standard formula.
FUNCTIONALITY: 8 | Controls, merging, scoring, undo and restart all worked without bugs, but the board is below the fold, the score is far from the board, and the opaque game-over screen hides the final position.
CONTINUE PLAYING: 6 | I would play another round to beat 2452 or try the 5x5 board, but the familiar gameplay would not hold me for long.
