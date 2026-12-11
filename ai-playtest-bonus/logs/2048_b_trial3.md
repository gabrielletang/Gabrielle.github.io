# Play log: 2048_b_trial3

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

## (b) Actions taken

1. Started the browser server and opened the URL. Saw a "2048 by HANAZAR" header, six stat boxes (Score, Best, Moves, Pts/Move, Play Time, Win Moves), a tagline, Undo (Z) / Watch AI / New Game buttons and 3x3/4x4/5x5 size buttons (4x4 selected). The board started below the fold at 800x700, so only its top edge showed.
2. Scrolled down 350px. Saw the full 4x4 board with two 2-tiles and a "How to play 2048" section under it.
3. ArrowDown: tiles slid down and a 4 spawned. The page did not scroll on arrow keys (good).
4. ArrowLeft: the two 2s merged into a 4 in the bottom-left. Movement was smooth.
5. ArrowDown: the 4s merged into an orange 8.
6. ArrowLeft: tiles moved left and a 2 spawned.
7. ArrowDown: two 2s merged into a 4.
8. ArrowDown: a new 2 spawned. No merge.
9. ArrowLeft: the row compacted and a 2 spawned.
10. ArrowLeft: 2+2 merged into a 4, giving a 4/4 stack in the bottom column.
11. ArrowDown: 4+4 made 8, so the bottom row had two 8s side by side.
12. ArrowLeft: 8+8 made 16. That was 10 moves.
13. Scrolled up. The stats read Score 44, Best 44, Moves 10, Pts/Move 4, Time 00:40, which matches my own count of the merges.
14. Pressed "z": undo worked. Score went to 28 and Moves to 9. The Undo button greyed out and its "(Z)" label disappeared, so undo is single-step only.
15. Scrolled back down and pressed ArrowLeft to redo the move. The 16 formed again, and the new tile spawned somewhere else (re-rolled).
16. Batch Down/Left/Down/Left: built an 8 next to the 16. The board stayed fairly sparse.
17. Another batch of 4: built 16, 8 and 8 along the bottom.
18. Batch of 8 including one Right: made a 32 in the corner.
19. Batch of 12: the Right moves pushed the 32 out of the corner (my strategy error), so the bottom row read 4, 32, 16, 4.
20. Batch of 16: 8, 32, 16, 4 on the bottom row, with a 16 above.
21. Batch of 16: made a 64 (dark red tile with white text).
22. Batch of 30: the bottom row read 32, 64, 32, 16.
23. Batch of 30: made a 128 (yellow) next to a 64. The board was getting fuller.
24. Batch of 40: the board was nearly full. The bottom row read 64, 128, 64, 8.
25. ArrowLeft (careful single move): the top row 2,2,4,2 became 4,4,2.
26. ArrowDown: merged 4+4 in column 1 and 2+2 in column 4.
27. Batch of about 31 with an Up: a second 128 appeared.
28. Batch of about 52: made a 256, plus two 64s and a 32.
29. Batch of about 52: the board was full but merges were still possible (256, 128, 64 and two 32s).
30. Batch of about 32: the "Game over" overlay with a "Try again" button appeared. The overlay is fully opaque and hides the final board, so I could not look over my final position. Undo was disabled.
31. Scrolled up. The final stats read Score 3452, Best 3452, Moves 285, Pts/Move 12, Play time 03:15, Win Moves "—".
32. Scrolled down and clicked "Try again": I got a fresh board with two 2s, so restarting works.
33. Quit the browser.

## (c) Final answer

I played one full game of the 4x4 2048 variant, about 285 moves, until game over. The best tile was 256 and the score was 3452. All four arrow keys worked every time with no input lag. Merges and scoring were correct: I checked the score after 10 moves against my own tally of merges. Tile colours are clear and get warmer as the values rise. The stats panel (moves, points per move, timer, best) is a nice touch. Undo with the Z key works but only goes back one step, and new tiles re-roll after an undo. "Try again" resets cleanly.

Minor friction:
- At 800x700 the board starts below the fold, so I had to scroll down to see it, and then the stats were off-screen while I played.
- The game-over overlay is fully opaque, so I couldn't review my final board.

I didn't try Watch AI or the 3x3 and 5x5 sizes. Otherwise it is a solid, faithful 2048 with no bugs that I saw.

PLAY SUMMARY: I played one full 4x4 game with the arrow keys, about 285 moves, mostly using a bottom-left corner strategy. I reached a 256 tile and a score of 3452 before the "Game over" screen. Along the way I checked the score against my own count of merges, tested single-step Undo with the Z key, and restarted with "Try again".
ENGAGEMENT: 7 | The classic merge loop felt satisfying, with clear colour progression and live stats, but it offers little beyond standard 2048.
FUNCTIONALITY: 8 | Controls, merging, scoring, undo and restart all worked correctly, but the board sits below the fold so the stats are off-screen while playing, and the game-over overlay hides the final board.
CONTINUE PLAYING: 6 | I'd play another round or try the 5x5 mode to beat 3452, but it is familiar territory.
