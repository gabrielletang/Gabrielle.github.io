# Play log: retroban_b_trial3

## (a) Playtester instructions (verbatim)

You are a playtester for a small web game. Your job is to judge the experience a human player would have.

Game: Retroban
URL: https://gabrielletang.github.io/Gabrielle.github.io/ai-playtest-bonus/retroban/b/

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

1. Started browser server and opened the URL. Saw a "Welcome to Retroban!" dialog with a "Click to start" button over a dimmed level; the header read "Novoban 0 1" (title, move counter, level number); toolbar icons at the bottom (previous, restart, menu, help, undo, next).
2. Clicked "Click to start" (400,396). Level 1 appeared: red brick walls, 2 yellow crates, 2 green X goal marks in the upper right column, white player figure. Mapped the grid and planned a solution (the level needs one crate to be parked temporarily so the player can get around).
3. Keys Up x4, Left x2, Down: player walked around the top and pushed the upper crate down one cell. Counter 7. Movement was instant and accurate.
4. Keys Left, Down, Right, Right: pushed that crate right twice along the middle row to sit under the goal column. Counter 11.
5. Keys Left, Left, Up, Right, Up, Right, Right, Down, Down, Down, Right, Down, Left: walked back around through the goal column, pushed the crate down two cells, then left into a parking spot beside the second crate. Counter 24; both crates side by side in the lower row, as planned.
6. Keys Down, Left, Left, Up, Up: pushed the second crate up two cells to the middle row. Counter 29.
7. Keys Down, Down, Right, Right, Up x5, Left, Left, Down, Left, Down, Right, Right: long loop around through the bottom and the goal column to get behind the crate, then pushed it right twice under the goals. Counter 45.
8. Keys Left, Down x3, Right, Right, Up x4: looped back down and pushed it up onto the top goal. The crate on a goal changes to a distinct ringed icon. Counter 55.
9. Keys Down x4, Left, Left, Up, Right, Down, Right, Up x3: freed the parked crate, pushed it right, then up the column onto the second goal. A "Level complete" dialog appeared: "Congratulations! Mission accomplished with 68 moves: UUUULLDLDRRLLURURRDDDRDL..." with "Continue with next level" and "Try again" buttons.
10. Clicked "Continue with next level". Level 2 loaded (counter 0, level 2), with a new layout of 2 crates and 2 goals.
11. Keys Left, Down: player moved twice (counter 2). Clicked the undo icon (503,614): the player stepped back one move and the counter went to 1. Undo works.
12. Quit the browser.

Notes: the controls (arrow keys) are obvious and responsive; the box-on-goal visual change and the end-of-level dialog give clear feedback. Small issues: the header says "Novoban" although the game is called Retroban, the move counter is drawn in very dim gray and hard to read, and there is no on-screen explanation of the goal (players must already know Sokoban). The level 1 puzzle was harder than a typical first level, which was satisfying but could frustrate beginners; undo and restart are available.

## (c) Final answer

I finished level 1 in 68 moves and briefly tried level 2. Arrow-key movement was instant and reliable, and pushing worked as expected. A crate turns into a ringed icon when it is on a goal, a completion dialog lists your moves, and moving to the next level and undo both worked. The level 1 puzzle was surprisingly tricky because you have to park one crate out of the way first, which felt good to solve. Minor problems: the header title reads "Novoban", not "Retroban"; the move counter is hard to see in dim gray; and nothing on screen explains the goal.

PLAY SUMMARY: I started the game, worked out the first level (it needed one crate parked out of the way temporarily), and solved it in 68 moves by pushing both crates up the goal column. I then continued to level 2, made a couple of moves and checked that the undo button worked.
ENGAGEMENT: 7 | Level 1 was a genuinely clever little puzzle that made me plan ahead, though the look is plain and there is no extra hook beyond classic Sokoban.
FUNCTIONALITY: 8 | Controls, pushing, the box-on-goal marker, the level-complete dialog, next level and undo all worked without bugs; I took points off for the "Novoban" title mismatch, the dim move counter and no in-game explanation of the goal.
CONTINUE PLAYING: 7 | The puzzles look well designed and the next level loaded right away, so I'd happily play a few more.
