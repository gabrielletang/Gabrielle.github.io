# Retroban (variant a) — playtest log, trial 5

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

## (b) Actions and observations

1. Started the browser server and opened the URL. I saw a dark pixel-art screen with a "Welcome to Retroban!" modal and a "Click to start" button. Behind it were a dimmed red-brick level, the header "Novoban 0 1" and a toolbar (prev, restart, menu, ?, undo, next).
2. Clicked "Click to start". Level 1 appeared: a small red-brick maze with 2 orange crates, 2 green X goals (stacked in the upper-right column) and a white stick-figure player. The header now read "Novoban 0 1", which I took to be the move count and the level number. Nothing on screen said what the controls were.
3. Pressed ArrowUp once. The player moved up one tile and the move counter went to 1, so arrow keys work.
4. Pressed Up x3, Left x2, Down. The player went around the top and pushed the upper crate down one tile (counter 7). Before moving I had to plan carefully, because the obvious route deadlocks: the two corridors that join the halves of the map get blocked.
5. Pressed Left, Down, Right, Right. The crate was pushed right twice along the middle row into the goal column (counter 11).
6. Pressed Left, Up, Up, Right, Right, Down, Down, Down. I looped over the top and pushed that crate down the goal column to the bottom area (counter 19).
7. Pressed Right, Down, Left. The crate was parked one tile left, next to the other crate (counter 22).
8. Pressed Down, Left, Left, Up, Up, Up. The second crate was pushed up the left column into the first crate's starting slot (counter 28).
9. Pressed Right, Right, Up, Up, Left, Left, Down, Left, Down, Right, Right. I went around, pushed the second crate down, then right twice into the goal column (counter 39).
10. Pressed Left, Up, Up, Right, Right, Down, Down, Down. The second crate was pushed down to the bottom of the goal column (counter 47).
11. Pressed Up, Left, Left, Down x3, Right, Right, Up x4. I walked around via the left column and pushed the crate up 4 tiles onto the top goal (counter 59). A crate on a goal changes look (green corner marks), which is clear feedback.
12. Pressed Down, Left, Left, Down, Down, Right, Down, Right, Up, Up. I pushed the parked first crate right into the goal column and up two tiles (counter 69).
13. Pressed Up. The final push put the crate on the second goal. A "Level complete" modal appeared: "Congratulations! Mission accomplished with 70 moves: UUUULLDLDRR..." (the full move string), with buttons "Continue with next level" and "Try again".
14. Clicked "Continue with next level". Level 2 loaded ("Novoban 0 2"): a new layout with 2 crates and 2 goals on the left side.
15. Pressed Left, Down. The player moved and the counter went to 2.
16. Clicked the undo icon in the toolbar. The last move was reverted and the counter went back to 1. Undo works.
17. Quit the browser.

## (c) Final answer

Notes: The controls (arrow keys) were never explained, but they are standard Sokoban and responded instantly with no input lag or missed keys. The move counter, the changed look of a crate on a goal, the clear level-complete modal (it even prints your full move string) and the working undo/restart toolbar all gave solid feedback. Level 1 is small but surprisingly tricky. Because of its two narrow connecting corridors, the obvious approach deadlocks, and it took real planning (parking crates and shuffling them down and back up the goal column) to solve it in 70 moves. That made solving it satisfying. Downsides: no instructions or control hints, the header labels "Novoban" (not "Retroban") with two unlabeled numbers, and the toolbar icons have no labels. There is no animation or sound, so it feels sparse. I found no bugs.

PLAY SUMMARY: I started the game and solved level 1, a 2-crate Sokoban puzzle, in 70 arrow-key moves. To avoid deadlocking the narrow corridors, I parked one crate in the lower area and routed both crates up the goal column one at a time. I then advanced to level 2, made a couple of moves and tested the undo button, which correctly reverted a move.
ENGAGEMENT: 7 | The level was compact but needed real planning to avoid deadlocks, which made solving it satisfying, though the presentation is sparse.
FUNCTIONALITY: 8 | Movement, pushing, the move counter, goal feedback, undo and level progression all worked flawlessly, but there are no control instructions and the header numbers/toolbar icons are unlabeled.
CONTINUE PLAYING: 7 | The puzzle quality makes me curious about later levels, although the minimal feedback and lack of polish make it less compelling for long sessions.
