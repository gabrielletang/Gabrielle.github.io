# Play log: 2048_b_trial5

## (a) Playtester instructions (verbatim)

You are a playtester for a small web game. Your job is to judge the experience a human player would have.

Game: 2048
URL: https://gabrielletang.github.io/Gabrielle.github.io/ai-playtest-bonus/2048/b/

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

1. Started browser, opened URL. Saw title "2048 by HANAZAR", six stat boxes (Score, Best·All, Moves, Pts/Move, Play Time, Win Moves), buttons Undo (Z) (greyed), Watch AI, New Game, and grid-size choices 3x3 / 4x4 (selected) / 5x5. Board was mostly below the fold at 800x700.
2. Scrolled down 400px. Board visible: a 4 top-left and a 2 in the bottom row. "How to play" instructions below the board.
3. ArrowDown: tiles slid down, new tile spawned; page did not scroll on arrow keys (good).
4. ArrowLeft: tiles slid left; new 2 spawned.
5. ArrowDown: 4+4 merged into an orange 8.
6. ArrowLeft: nothing could move; board unchanged, no tile spawned (correct no-op handling).
7. ArrowDown: new 2 spawned on the right.
8. ArrowLeft: 2+2 merged into 4.
9. ArrowRight: tiles shifted right; switched to a bottom-right corner plan.
10. ArrowDown: column 4,4 merged into 8; bottom row now 2, 8, 8.
11. ArrowRight: 8+8 merged into 16 in the bottom-right corner.
12. ArrowDown: 2+2 merged into 4 on the right column.
13. ArrowRight: small shifts only.
14. ArrowDown: tiles settled down.
15. ArrowDown: 2+2 merged into 4 in column 2.
16. ArrowDown: 4+4 merged into 8; right column 2+2 merged.
17. ArrowDown: right column 4+4 merged into 8.
18. ArrowDown: 2+2 merged into 4.
19. ArrowDown: 4+4 merged into 8; bottom row now 2, 8, 8, 16.
20. ArrowRight: 8+8 merged into 16; bottom row 2, 16, 16 (one merge per pair, as expected).
21. ArrowRight: 16+16 merged into a red 32 in the corner.
22. Scrolled up: Score 132, Best 132, Moves 18, Pts/Move 7, Play Time 01:12. Moves count matched my effective moves (the no-op did not count).
23. Pressed Z (undo): score went back to 96, moves 17, Undo button greyed and label changed to "Undo" (single-step undo).
24. Scrolled down: board was restored exactly to the state before the last move.
25. ArrowRight again: 32 formed again, but the new tile spawned in a different spot (spawn is re-rolled after undo).
26. ArrowDown: bottom row 2, 2, 2, 32.
27. ArrowRight: rightmost pair merged; bottom row 2, 2, 4, 32 after the spawn.
28. ArrowRight: 2+2 merged; row 4, 4, 32.
29. ArrowRight: 4+4 merged to 8; bottom row 8, 32.
30. ArrowDown: column tiles settled.
31. ArrowLeft: this broke my corner; 32 moved out of the corner (my mistake).
32. ArrowDown: column 8+8 merged into 16; bottom row 2, 16, 32.
33. ArrowRight: bottom row realigned to the right corner. Scrolled up: Score 172, Moves 26, Play Time 01:55.
34. Clicked Watch AI: button turned red "Stop AI" and the AI played very fast on MY game. In about 4 seconds it got to score 668 and 68 moves, with two 64 tiles.
35. Clicked Stop AI: it stopped at score 856, 96 moves. Note: the AI's moves count toward the score and "Best · All", so the best score no longer reflects only my play.
36. Scrolled down; took over manually with a top-left corner plan. ArrowUp: 4+4 merged into 8 in column 3.
37. ArrowUp: 2+2 merged into 4 in column 1.
38. ArrowLeft, ArrowUp: 8+8 merged into 16.
39. ArrowUp: 16+16 merged into 32 (top row now 64, 32, 64, 8).
40. ArrowUp: 2+2 merged into 4 on the right.
41. ArrowUp: 4+4 merged into 8.
42. ArrowUp: 8+8 merged into 16 at the top right.
43. ArrowUp, ArrowLeft: 2+2 and 4+4 merges; row 1 became 8, 32, 4.
44. ArrowUp: 32+32 merged into 64; top row 64, 64, 64, 16.
45. ArrowLeft: 64+64 merged into a yellow 128 in the top-left corner. Satisfying.
46. Left/Up x4: 4+4 and 16+16 merges; a 32 formed under the 128.
47. Up/Left x6: board did not change (all no-ops, which is correct; I was locked in that direction).
48. ArrowRight (forced): row shifted, and a 2 spawned in the top-left corner, which pushed my 128 out of the corner.
49. Up/Right x4: 8+8 merged into 16; 2+2 merges.
50. Mixed Up/Left/Up/Right x8: small changes.
51. Scrolled up: Score 1260, Moves 119, Time 03:18. The Watch AI button showed a blue keyboard focus ring left over from my earlier click.
52. Pressed Left, Down, Right, Up quickly as one burst. Moves went 119 to 123, so all four quick inputs were registered.
53. Scrolled down: board had 2 empty cells and several available pairs (4/4, 2/2, 4/4).
54. Pressed 8 moves (Up, Left, Up, Left, Down, Right, Up, Left). Result: a "Game over" screen with a "Try again" button. The overlay is fully opaque and hides the final board, so I could not see how the board filled up.
55. Scrolled up: final Score 1288, Best 1288, Moves 128 (5 of the last 8 inputs counted), Time 03:28, Win Moves "—". The Undo button was greyed out, so I could not step back to look at the final position.
56. Clicked "Try again": a new 4x4 board with two 2s appeared. Restart works.
57. Quit the browser.

## (c) Final answer

I played a full round of 2048 on the 4x4 board until game over (128 moves, final score 1288, best tile 128).

What worked well:
- Arrow keys respond right away and do not scroll the page.
- Slides and merges follow standard 2048 rules: one merge per pair, and the pair nearest the wall merges first.
- When no tile can move, the key does nothing and no tile spawns.
- Quick bursts of key presses all register.
- The Z key and the Undo button restore the previous board exactly, including score and move count.
- The stat panel (score, best, moves, points per move, timer) is a nice extra.
- Tile colors get warmer as values grow, so progress is easy to read.

Frustrations and issues:
- At 800x700 the board sits below the fold. To see both the board and the score I had to keep scrolling up and down.
- Undo is only one step, and it is disabled on the Game over screen.
- The Game over overlay is fully opaque. It hides the final board, so I could not check why the game ended, even though a few moves earlier there were open cells and pairs to merge.
- "Watch AI" plays on your current game, and its moves count toward your score and "Best · All", so the best score is no longer your own.
- After clicking Watch AI, the button kept a keyboard focus ring.
- I did not see any merge or score-pop animation in my screenshots, so feedback felt a bit flat.

PLAY SUMMARY: I played the 4x4 board with arrow keys: about 26 manual moves building a 32 in the bottom-right corner, then tested Z/Undo (it worked, one step only) and the Watch AI feature, which played about 70 fast moves on my game before I stopped it. I took over again manually, built a 128 in the top-left corner, and kept playing until a Game over screen appeared at 128 moves and a score of 1288, then clicked Try again, which restarted cleanly.
ENGAGEMENT: 6 | The classic merge loop and the extra stats make it pleasant, but it is standard 2048 with little new, and the AI button takes away some sense of ownership.
FUNCTIONALITY: 7 | Controls, merge rules, no-op handling, undo and restart all work reliably, but the board is below the fold, undo is one step only, the opaque game-over screen hides the final board, and AI moves count toward your best score.
CONTINUE PLAYING: 5 | I would play another round or try 5x5, but nothing here would keep me coming back over other 2048 versions.
