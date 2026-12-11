# Play log: 2048_a_trial2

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

1. Started browser, opened URL. Saw title "2048 by HANAZAR", six stat cards (Score, Best·All, Moves, Pts/Move, Play Time, Win Moves), buttons Undo (Z) [greyed], Watch AI, New Game, and size selectors 3x3 / 4x4 (selected) / 5x5. Board is mostly below the fold at 800x700.
2. Scrolled down 400px. Saw full 4x4 board with two 2-tiles, plus "How to play" text (arrow keys or swipe). Score cards are now off-screen.
3. ArrowDown: tiles slid, a 4 spawned. Page did not scroll on arrow keys (good).
4. ArrowLeft: two 4s formed column; new 2 spawned.
5. ArrowDown: 4+4 merged into 8 (orange tile).
6. ArrowLeft: 2+2 merged to 4; bottom row 8,4,2.
7. Down, Left, Down, Left: all invalid (tiles already packed); correctly no new tile spawned.
8. ArrowRight: row shifted right, new 4 spawned.
9. Down, Left, Down: several tiles spawned/moved.
10. ArrowLeft: row compressed, new 2 spawned.
11. ArrowDown: 4+4 merged into 8 in left column.
12. ArrowLeft: 2+2 merged into 4.
13. ArrowRight: tiles moved right.
14. ArrowDown: 4+4 merged into 8 in right column; two 8s side by side.
15. ArrowRight: 8+8 merged into first 16.
16. Scrolled up: Score 52, Best 52, Moves 14, Pts/Move 3, Play time 00:57, Win moves "—". Stats update live.
17. Pressed Z: undo worked - Score 36, Moves 13; Undo button greyed and label changed to "Undo" (single-level undo).
18. Scrolled down, ArrowLeft: 8s merged left into 16 instead.
19. Left, Down, Left, Down: built 8s and a second 8 pair.
20. Left, Down, Left, Down: two 16s formed.
21. Right, Down, Left, Down, Left: got first 32.
22-26. Batches of 6-12 moves alternating Left/Down with occasional Right: reached 64 (shot 26), then two 16s/32s.
27-30. More batches, including one Up: two 32s formed on the same row, then Left merged into a second 64.
31-33. Continued: 64+64 merged into 128 (yellow tile) at bottom row.
34-35. Batch with an Up move filled the board (no empty cells), corner strategy broken.
36-39. Left merged 4s->8s, Left 8+8->16, Down twice merged 2+2 and 4+4 in right column; board loosened a bit.
40-41. Down then Right: 16+16->32 and 32+32->64 at bottom-right.
42-44. Batches of 10-20 Down/Right moves; built a second 64 next to the 128 but board kept clogging.
45. Batch of 20 moves: game ended. An opaque "Game over" panel with "Try again" button fully replaced the board, so I could not see my final board.
46. Scrolled up: Score 1724, Best 1724, Moves 172, Pts/Move 10, Play time 03:33, Win moves "—".
47-48. Scrolled down and clicked "Try again": fresh board with two 2s appeared; restart works.
49. Quit browser.

Notes during play: controls were instant and reliable; invalid moves correctly ignored; tile colors distinguish values well; merges felt satisfying. Did not notice smooth sliding animations in the still screenshots. Frustrations: at 800x700 the board and the score can't be seen at the same time, so I had to scroll to check progress; the game-over overlay hides the final board; undo is only one step. Extras (Watch AI, 3x3/5x5, detailed stats) are a nice touch, though I didn't use them.

## (c) Final answer

I played one full 4x4 game from start to Game over: 172 moves, final score 1724, highest tile 128. I mostly used the arrow keys with a corner strategy (Left/Down, Right/Down). I also tried Undo (Z) once and used "Try again" at the end. The core 2048 mechanics all worked correctly. Merges were right and invalid moves didn't spawn tiles. The stats panel (score, moves, points per move, timer) updated as I played. Usability problems: in an 800x700 window the board and the score didn't fit on screen together. Undo only goes back one step. The game-over panel is opaque and hides the final board.

PLAY SUMMARY: I played a full 4x4 game with the arrow keys until Game over, finishing at 1724 points in 172 moves with a top tile of 128. Along the way I tried single-step Undo with the Z key, looked at the live stats panel, and restarted with "Try again".
ENGAGEMENT: 7 | The classic merge loop felt satisfying, and the extra stats gave some sense of progress, but it is standard 2048 with nothing new in how it plays.
FUNCTIONALITY: 8 | Controls, merges, spawning, undo, stats and restart all worked without bugs, but the board and score don't fit on screen together and the opaque game-over panel hides the final board.
CONTINUE PLAYING: 6 | I'd play another round or two to beat 1724 or try 5x5, but the gameplay is familiar enough that I wouldn't stay long.
