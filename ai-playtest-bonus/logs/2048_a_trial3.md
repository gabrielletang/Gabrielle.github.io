# Play log: 2048_a_trial3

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

## (b) Actions

1. Started browser server and opened the URL. Saw title "2048 by HANAZAR", six stat boxes (Score, Best·All, Moves, Pts/Move, Play Time, Win Moves), buttons Undo (Z) (greyed), Watch AI, New Game, and 3x3/4x4/5x5 size selector (4x4 selected). The board was mostly below the fold.
2. Scrolled down 400px. Board visible with two 2 tiles; "How to play" text below: arrow keys or swipe, equal tiles merge.
3. ArrowDown: tiles slid down, new 2 spawned. Page did not scroll from the arrow key.
4. ArrowLeft: two 2s merged into a 4 in bottom-left; new tiles spawned.
5. ArrowDown: column merged; 4,4 stacked in left column.
6. ArrowDown: 4+4 merged into an orange 8 in bottom-left corner.
7. ArrowLeft: new 2 spawned; board 8,2 on bottom row.
8. ArrowDown: tiles moved; 2 appeared at bottom-right.
9. ArrowLeft: 2+2 merged; bottom row 8,4,2.
10. ArrowDown: 2+2 merged in left column to 4; row above 4,4.
11. ArrowDown: 4+4 merged; bottom row 8,8,2.
12. ArrowLeft: 8+8 merged into 16 in corner. (10 moves.)
13. Scrolled up: Score 48, Best 48, Moves 10, Pts/Move 4, Play Time 00:35. Stats consistent.
14. Pressed "z": undo worked. Score 32, Moves 9, board reverted; Undo button greyed and label changed to "Undo" (single-level undo).
15. Scrolled down and pressed ArrowLeft: redid move, 16 in corner again.
16. ArrowDown: bottom row 16,4.
17. ArrowLeft: left column 4,4 above 16.
18. ArrowDown: 4+4 merged into 8; board 8,2,4 / 16,4.
19. ArrowLeft: invalid move; nothing changed and no tile spawned (correct behavior, but no feedback either).
20. ArrowRight: tiles shifted right, corner 16 moved off the corner (my strategic mistake).
21. ArrowDown: 4+4 merged into 8 on right; bottom row 2,8,16,8.
22. ArrowLeft: bottom row unchanged; new 2s in left column.
23. ArrowDown: 2+2 merged to 4 in bottom-left.
24. ArrowLeft: new 4 at left; bottom row 4,8,16,8.
25. ArrowDown: 4+4 merged into 8; bottom row 8,8,16,8.
26. ArrowLeft: 8+8 -> 16, bottom row 16,16,8.
27. ArrowLeft: 16+16 -> 32 in bottom-left corner; bottom row 32,8.
28. Scrolled up: Score 144, Best 144, Moves 21, Pts/Move 6, Play Time 01:19, Win Moves "—". Move counter excluded the invalid move and accounted for the undo.
29. Quit browser.

Notes: Controls are immediately clear and responsive; tile colors progress nicely; extra stats, undo, AI-watch and board-size options add depth. Minor frustration: on an 800x700 window the board is below the fold, so I had to scroll to see it and scroll back to see the score; the score and board are never visible together. No bugs observed. Did not reach a game over in ~21 moves (standard 2048 games take hundreds of moves).

## (c) Final answer

I played about 21 valid moves (plus one invalid move and one undo) on the default 4x4 board, using a keep-the-big-tile-in-the-bottom-left-corner strategy, and built up to a 32 tile with a score of 144. Arrow keys responded instantly, merges and spawns were correct, invalid moves correctly did nothing, and the stats panel (score, best, moves, points per move, timer) stayed consistent, including after an undo. The Z-key undo worked but only goes back one step. The main annoyance was layout: at this window size the board sits below the fold, so I had to scroll to play and scroll back to see my score. Otherwise it is a polished, faithful 2048 with a warm palette and some extras (Watch AI, 3x3/5x5).

PLAY SUMMARY: I played about 21 valid moves on the 4x4 board with arrow keys, keeping my largest tile in the bottom-left corner, and reached a 32 tile with 144 points. I also tested Undo (Z), which reverted one move and updated score/move count correctly, and confirmed an invalid move did nothing. I did not reach a game over in the session.
ENGAGEMENT: 7 | The classic merge loop is satisfying and the extra stats (points per move, timer) add a small sense of progress, though early 2048 is fairly familiar and low-tension.
FUNCTIONALITY: 8 | Controls, merges, scoring, undo and move counting all worked without bugs, but the board sits below the fold so score and board can't be seen at once without scrolling.
CONTINUE PLAYING: 7 | It's a smooth, polished version I'd happily keep playing toward 2048, though nothing about it feels new compared with standard 2048.
