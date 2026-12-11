# Retroban (a) - Playtest Log, trial 3

## (a) Playtester instructions (verbatim)

You are a playtester for a small web game. Your job is to judge the experience a human player would have.

Game: Retroban
URL: https://gabrielletang.github.io/Gabrielle.github.io/ai-playtest-bonus/retroban/a/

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

1. Started the browser and opened the URL. Saw a "Welcome to Retroban!" dialog with a "Click to start" button over a dimmed level. The header read "Novoban 0 1" (collection name, move counter, level number). There were six icon buttons at the bottom (previous, restart, menu, help, undo, next).
2. Clicked "Click to start". Level 1 showed: a red-brick maze, 2 orange boxes, 2 green X goals stacked in the upper right column, and a white player figure. I worked out on paper that the upper-left box can only go down, and that the lower box has to be parked out of the way first. I planned a full route before moving.
3. Pressed Up x4, Left x2. The player walked to the top-left floor tile. The counter read 6. Moves were instant and stayed on the grid.
4. Pressed Down, Left, Down, Right, Right. This pushed box 1 down into the middle row and then right twice, to the cell below the goal column (counter 11).
5. Pressed Left, Up, Up, Right, Right, Down, Down, Down, Right, Down, Left. I walked around the top, pushed box 1 down the right column twice, then pushed it left into row 5. Both boxes now sat side by side in row 5 (counter 22).
6. Pressed Down, Left, Left, Up, Up. I looped below and pushed box 2 up the left column into the middle row (counter 27).
7. Pressed Down, Down, Right, Right, Up x5, Left, Left, Down, Left, Down, Right, Right. This was a long walk all the way around the maze, then I pushed box 2 right twice to the base of the goal column (counter 43).
8. Pressed Left, Down x3, Right, Right, Up x4. I went around the bottom and pushed box 2 up to the top goal. The box changed to a green-marked "on goal" icon (counter 53).
9. Pressed Down x4, Left, Left, Up, Right, Down, Right, Up x3. I pushed box 1 right into the column and then up onto the second goal. A "Level complete" dialog appeared: "Congratulations! Mission accomplished with 66 moves:" followed by the full move string (UUUULLDLDRRL...). It offered "Continue with next level" and "Try again".
10. Clicked "Continue with next level". Level 2 loaded (header "Novoban 1 2"; it looks like a keypress may have been counted along with the click). The layout was new: 2 boxes and 2 goals on the left side.
11. Pressed Up. The player pushed the upper box up one cell.
12. Clicked the undo icon. The push was cleanly reverted and the counter went back to 0.
13. Clicked the "?" help icon. A clear "How to play" dialog listed the rules and hotkeys: R restart, U/Z undo, N/P next/previous level, C collection, A animation, S show solution, H help.
14. Clicked OK and quit the browser.

## (c) Final answer

What I noticed:
- The controls are simple and responsive. Arrow keys move one tile per press, and the move counter updates live.
- The pixel-art style is clean and readable. Walls, boxes, goals and the player are easy to tell apart, and a box on a goal gets a distinct icon.
- Pushing worked correctly. I saw no clipping, double moves or other bugs.
- On-screen buttons (undo, restart, help, level navigation) are a plus. Undo works well and the help dialog is thorough.
- The welcome screen explains nothing. A new player only learns the rules from the "?" button, and the icon-only toolbar has no labels.
- Level 1 was a satisfying small puzzle. The goals are in a narrow dead-end column, so you have to think about order, and the solution needs a lot of walking back and forth (66 moves).
- The win dialog with the move string is a nice touch. It is the same classic Sokoban gameplay, though, with no sound and no extra flair. The header says "Novoban" (the level collection) while the title says "Retroban", which is slightly confusing.

PLAY SUMMARY: I started the game and planned a route through level 1 (two boxes, two goals in a narrow dead-end column), then solved it in 66 moves by parking the boxes, walking around the maze and pushing each one up into the goal column. I went on to level 2, made a push and undid it with the undo button, and read the help dialog.
ENGAGEMENT: 7 | The first puzzle needed real planning about the order of pushes, which felt satisfying to crack, though it is classic Sokoban with no new twist or audio.
FUNCTIONALITY: 8 | Movement, pushing, the move counter, undo, the win dialog and level progression all worked flawlessly, with small minus points because the start screen gives no instructions and the toolbar icons have no labels.
CONTINUE PLAYING: 7 | Level 2 looked like a fresh puzzle and undo/restart make experimenting painless, so I would happily do a few more levels.
