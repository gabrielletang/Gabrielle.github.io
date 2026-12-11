# Play log: 2048_b_trial4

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

1. Started the browser server and opened the URL. I saw the title "2048 by HANAZAR", six stat boxes (Score, Best · All, Moves, Pts/Move, Play Time, Win Moves), the buttons Undo (Z) (greyed out), Watch AI and New Game, and the grid sizes 3x3/4x4/5x5 with 4x4 selected. The board was mostly below the fold.
2. Scrolled down 400px. The 4x4 board showed two 2s stacked in column 1, with a "How to play 2048" section below.
3. ArrowDown: the 2s merged into a 4 and a new 4 spawned. The page did not scroll on arrow keys, which was good.
4. ArrowLeft: the tiles slid left and a 2 spawned.
5. ArrowDown: the 4s merged into an 8 (the tile turned orange).
6. ArrowDown: the 2s merged into a 4 in the right column.
7. ArrowLeft: the bottom row became 8,4,2.
8. ArrowDown: the tiles moved and a 2 spawned.
9. ArrowDown: the bottom row became 8,4,2,2.
10. ArrowLeft: the bottom row became 8,4,4. Each tile merged only once per move, as in standard rules.
11. ArrowLeft: the bottom row became 8,8.
12. ArrowLeft: the bottom row became 16.
13. Scrolled up to the stats: Score 48, Best 48, Moves 10, Pts/Move 4 (48/10 = 4.8, so the value is truncated), Play Time 00:41. The Undo (Z) button was now active.
14. Pressed Z: the last move was undone (Score 28, Moves 9). The button greyed out and its label changed to "Undo", so only one undo is allowed.
15. Scrolled back to the board and made six moves (L/D alternating). The board had 16 in the corner, 8 above it and two 4s.
16. Made eight more L/D moves. The bottom row became 16,8,8,2.
17. ArrowLeft: 16,16,2, with another 16 above.
18. Left then Down: a 32 in the bottom-left corner, with 16 and 8 above it.
19. Made eight mixed moves. The 32 stayed in the corner.
20. Made six D/L moves. The board was 32,8,2 / 2,16,4 / ...
21. Right then Down: the 32 moved out of the corner (my mistake). The merges looked correct.
22. Down then Right, then Left then Down: I rebuilt toward the left side.
23. Left then Down: the left column became 8,8,32.
24. Down then Left: the left column became 32 over 32, with 8,8 and 4,4 beside them.
25. ArrowDown: a triple merge created a 64. The bottom row became 64,16,8,2. This was satisfying.
26. Made 10 moves: 64 and 32 on the bottom row.
27. Made 10 more moves: the bottom row became 64,32,4,8.
28. Made 20 more moves: a 128 appeared (yellow tile).
29. Checked the stats: Score 816, Moves 75, Pts/Move 10, Time 02:24.
30. Made 30 more moves: the bottom row became 2,64,128,16. My corner strategy was drifting.
31. Made a single Down to check spawning: the merge and spawn were correct (one new 2).
32. Made 40 more moves: the board filled up with 16,64,128,32 on the bottom.
33. Left then Down: two 128s were on the board but not adjacent.
34. Made 30 more mixed moves. Partway through, the game ended. The board just before the end was full (2,_,8,2 / 4,_,128,32 / 8,2,16,128 / 2,4,4,2). The "Game over" screen with a "Try again" button covered the whole board with an opaque panel, so I could not see the final position. Because I was pressing moves in batches, I didn't see the exact moment the game ended.
35. Scrolled up: final Score 1696, Best 1696, Moves 155, Pts/Move 10, Play Time 03:13. Undo was disabled at game over.
36. Clicked "Try again": a fresh board appeared with two 2s, so the restart worked.
37. Quit the browser.

## (c) Final answer

Notes: The controls were immediate and clear. Arrow keys worked without page focus and did not scroll the page. The rules were standard (one merge per tile per move, one spawn per valid move), and merges looked correct every time I checked. The warm color ramp makes tiles easy to read. The stats panel is a nice touch (moves, points per move, play time). Undo is limited to one step and greys out after use, which keeps it fair. It is also disabled at game over.

Frictions:
- On an 800x700 window the board starts below the fold, so I had to scroll before playing.
- I noticed no slide or merge animations in the screenshots, so feedback felt static.
- The Game over panel is fully opaque, so the final board is hidden, and it does not repeat the final score.
- Pts/Move is truncated (4.8 shown as 4).

None of these broke the game. It is a faithful, polished but conventional 2048 that held my attention through one full round (155 moves, max tile 128).

PLAY SUMMARY: I played one full round of 4x4 2048 with the arrow keys, mostly using a bottom-left corner strategy, and built up to a 128 tile with a final score of 1696 over 155 moves before reaching Game over. I also tested Undo (Z), which reverted one move and then disabled itself, checked the stats panel, and used "Try again" to restart.
ENGAGEMENT: 7 | The classic merge loop and the satisfying chain merges (32+32 into 64, the jump to 128) kept me engaged, but it offers nothing beyond standard 2048.
FUNCTIONALITY: 8 | Controls were responsive and merges, spawns, score, undo and restart all worked correctly, with minor issues: the board starts below the fold, the game-over panel hides the board, and Pts/Move is truncated.
CONTINUE PLAYING: 6 | It's a clean, pleasant version I'd happily play another round of, but familiarity with 2048 limits my drive to keep going.
