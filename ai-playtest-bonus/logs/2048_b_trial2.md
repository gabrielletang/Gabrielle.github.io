# Play log: 2048_b_trial2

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

1. Started the browser and opened the URL (shot 1). Saw the title "2048 by HANAZAR", six stat boxes (Score, Best·All, Moves, Pts/Move, Play Time, Win Moves), the buttons Undo (Z), Watch AI and New Game, size buttons 3x3/4x4/5x5 with 4x4 selected, and the board top. At 800x700 the board sat mostly below the fold.
2. Scrolled down 350 px (shot 2). The full 4x4 board was visible with two 2-tiles and "How to play" instructions below it.
3. ArrowDown (shot 3). Tiles slid and merged into a 4, and a new 2 spawned. The arrow key did not scroll the page.
4. ArrowLeft (shot 4). Tiles slid left and a new 2 appeared.
5. ArrowDown (shot 5). The move was valid and a 2 spawned at the top.
6. ArrowLeft (shot 6). The move was valid.
7. ArrowDown (shot 7). The 2s merged, giving the bottom row 4,4,4.
8. ArrowLeft (shot 8). 4+4 made 8, giving 8,4 in the bottom row. Merging order was correct and the 8 had a distinct orange colour.
9. ArrowDown (shot 9). The move was valid.
10. ArrowLeft (shot 10). 2+2 made 4.
11. Scrolled up (shot 11). The stats showed Score 24, Best 24, Moves 8, Pts/Move 3 and Time 00:32. The score matched my own count of the merges.
12. Scrolled down and pressed ArrowDown (shots 12-13). The move was valid.
13. ArrowLeft (shot 14). The move was valid.
14. ArrowDown (shot 15). 4+4 made 8 in the left column, giving two 8s stacked.
15. ArrowDown (shot 16). 8+8 made 16 in the bottom-left corner.
16. ArrowLeft (shot 17). The move was valid.
17. Pressed "z" to test Undo (shot 18). The board returned exactly to the previous state, and the Undo button greyed out, so there is a single level of undo.
18. ArrowLeft again (shot 19). The move was redone, with a different spawn.
19. ArrowDown (shot 20). The bottom row became 16,4,4.
20. ArrowLeft (shot 21). 4+4 made 8, giving 16,8.
21. ArrowDown (shot 22) and ArrowDown (shot 23). 4+4 made 8 in column 1.
22. ArrowLeft (shot 24) and ArrowLeft (shot 25). 2+2 made 4 in the bottom row.
23. ArrowDown (shot 26). The move was valid.
24. ArrowRight (shot 27). This was a mistake: it pulled the 16 out of the corner.
25. ArrowDown (shot 28), ArrowRight (shot 29) and ArrowDown (shot 30). 8+8 made 16, putting two 16s side by side.
26. ArrowLeft (shot 31). 16+16 made 32, and 32 had a red-orange tile. The merges were satisfying.
27. Scrolled up (shot 32). The stats showed Score 152, Moves 25, Pts/Move 6 and Time 01:41.
28. Clicked Watch AI and waited 3 s (shots 33-34). The AI played very fast: in about 3 s it reached Moves 59 and Score 468. The button turned red and read "Stop AI".
29. Clicked Stop AI and scrolled down (shots 35-36). The AI had built 64,64,32 in the bottom row. This counts as a feature test, not my own play.
30. ArrowLeft (shot 37). 64+64 made 128, shown in yellow.
31. ArrowDown (shot 38), ArrowDown (shot 39) and ArrowLeft (shot 40). The moves were valid.
32. Clicked "3x3" (shot 41), waited (shot 42) and scrolled up (shot 43). Nothing happened. The button showed only a pressed or hover shade, and the board stayed 4x4 with the game continuing.
33. Clicked "3x3" again (shots 44-45). There was again no change.
34. Clicked "5x5" (shots 46-47). There was no change either. **The board-size buttons appear non-functional**, at least during a game in progress. No confirmation or message appeared.
35. Scrolled down and sent the four-key sequence Down, Left, Down, Left in one command (shots 48-49). Only part of it seemed to take effect, which is probably input dropped during the animation when keys are sent rapidly, so I switched to sending one key at a time.
36. Sent Down, Right, Down, Left one at a time (shots 50-53). The first Down was a no-op because no tile could move; no tile spawned, which is correct.
37. Sent Down, Left, Down, Left, Down, Right (shots 54-59). The moves were valid and the board was mid-game.
38. Sent Down, Left x3 cycles (shots 60-65). The left column held two 16s, and the 128 stayed in the bottom row.
39. Sent eight more moves, mostly Down and Left (shots 66-73). 16+16 made 32 in the bottom-left.
40. Sent eight more moves, Down, Left and Right (shots 74-81). The board was filling up.
41. Sent eight more moves (shots 82-89), then ArrowLeft (shot 90). 8+8 made 16 and 2+2 made 4.
42. Sent ten more moves (shots 91-100). There were two 32s on the board.
43. Sent twelve more moves, including one Up (shots 101-112). Up broke my corner structure, and the 128 moved off the bottom row.
44. Sent twelve more moves (shots 113-124). The board was nearly full and only the top row was empty.
45. Sent twelve more moves using all four directions (shots 125-136). 32+32 made 64 in row 3, alongside 64,32,32,16.
46. ArrowLeft x2 (shots 137-138). 32+32 made 64, then 64+64 made 128. There were now two 128s, but they were not adjacent.
47. Sent fourteen more moves (shots 139-152). 128+128 made 256.
48. Sent sixteen more moves (shots 153-169). The board held 256, 64 and others.
49. Sent twenty more moves cycling Down, Left, Right, Up (shots 170-190). The game ended at shot 188. A "Game over" panel with a "Try again" button replaced the board completely, with an opaque cover, so the final tile layout could not be seen. I checked the last board (shot 187 plus the following Right move): game over looked legitimate.
50. Scrolled up (shot 191). The final stats were Score 2272, Best·All 2272, Moves 197, Pts/Move 11, Play Time 05:32 and Win Moves "—". The Undo button was disabled at game over.
51. Scrolled down and clicked "Try again" (shots 192-193). A fresh 4x4 board appeared with two 2-tiles, so restart works.
52. Quit the browser.

## (c) Final answer

I played a full round of the 4x4 game, from the start to "Game over". It took 197 moves (a small part of these was a brief Watch AI test), finished with a score of 2272, and the best tile was 256. I also tested Undo, Watch AI/Stop AI, the board-size buttons and Try again.

**What worked well**
- Arrow-key controls responded immediately and didn't scroll the page.
- Merges and scoring were correct; I checked the early score by hand.
- No-op moves didn't spawn a tile.
- Tile colours change clearly as values grow.
- Undo (Z key or button) restored the exact previous state.
- The stats panel (moves, points per move, timer, best score) is a nice extra.
- Watch AI is a fun feature and plays well.
- Try again started a new game cleanly.

**What was frustrating**
- At this window size the board sits below the stats and buttons. I had to scroll back and forth to see the board and the score together.
- The 3x3 and 5x5 size buttons did nothing when I clicked them during a game. There was no change and no message, so they looked broken.
- Undo is only one level deep, and it is disabled at game over.
- The Game over panel completely covers the board, so you can't see the final position.
- Keys pressed in very quick succession sometimes seemed to be dropped.
- Apart from the stats, it is standard 2048, so the novelty is limited.

PLAY SUMMARY: I played a full 4x4 round of 2048 with the arrow keys until "Game over", reaching a 256 tile and a score of 2272 over 197 moves (including a brief Watch AI test). Along the way I tested Undo (Z), Watch AI/Stop AI, the 3x3/5x5 size buttons and the Try again restart.
ENGAGEMENT: 6 | The classic merge loop and the extra stats panel kept me playing, but it is essentially standard 2048 with little new to hook a player.
FUNCTIONALITY: 6 | Core movement, merging, scoring, undo, AI and restart all worked correctly, but the board-size buttons appeared non-functional, the board sits below the fold, and the game-over cover hides the final board.
CONTINUE PLAYING: 5 | I'd play another round or two casually, but the broken size options and familiar gameplay give limited reason to keep coming back.
