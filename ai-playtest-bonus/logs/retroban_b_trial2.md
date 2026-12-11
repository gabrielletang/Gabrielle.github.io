# Play log: retroban_b_trial2

## (a) Playtester instructions (verbatim)

```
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

=== HOW YOUR BROWSER WORKS (technical setup only) ===
Your browser is a real Chromium window controlled through the shell. It sees only pixels, like a human.
1. Start it: run `nohup python3 /home/claude/harness/server.py 9126 retroban_b_trial2 > /tmp/retroban_b_trial2.log 2>&1 &` then `sleep 4`.
2. Control it with `python3 /home/claude/harness/ctl.py 9126 <command>`:
   open URL | click X Y | key "ArrowLeft ArrowDown" | type TEXT | scroll DY | wait SECONDS | shot | quit
   Every command prints the path of a fresh 800x700 screenshot. Look at it with the Read tool before deciding your next action. Coordinates are pixels in that screenshot.
3. Interact ONLY through these commands and screenshots. Do not read the game's files, page source, or DOM, and do not use any other way to inspect the game.
4. When finished, run `python3 /home/claude/harness/ctl.py 9126 quit`.
5. Write a play log to /home/claude/logs/retroban_b_trial2.md containing: (a) the full playtester instructions above, verbatim; (b) a numbered list of every action you took and what you saw after it; (c) your final answer, including the final block.
Then give your final answer (ending with the required block) as your reply.
```

## (b) Actions and observations

1. Started the browser server and opened the game URL. I saw a "Welcome to Retroban!" dialog with a "Click to start" button over a dimmed level. The header read "Novoban 0 1" (title, move counter, level number). A toolbar at the bottom had icons for previous, restart, menu, help, undo and next.
2. Clicked "Click to start". Level 1 appeared: a red-brick room with 2 yellow crates, 2 green X targets in the upper right, and a white player figure. I worked out a full solution before moving, because one box sits in a corridor and both boxes block each other's routes.
3. Pressed Up x4 and Left x2. The player walked into the top-left area above box A, and the counter went to 6. Arrow-key movement was immediate and smooth.
4. Pressed Down, Left, Down, Right, Right. This pushed box A down, then right twice into the right column of the middle row. Counter: 11.
5. Pressed Left, Up, Up, Right, Right, Down, Down, Down. The player went around, then pushed box A down the right column twice to just above the player's start position. Counter: 19.
6. Pressed Right, Down, Left. This pushed box A left into the lower-middle cell, which cleared the route to the lower area. Counter: 22.
7. Pressed Down, Left, Left, Up, Up. This pushed box B up the left corridor to the middle row. Counter: 27.
8. Pressed a 16-key route (D D R R U U U U U L L D L D R R). The player walked all the way around and pushed box B right twice into the right column. Counter: 43.
9. Pressed L D D D R R U U U U. The player went down the left corridor and around, then pushed box B up onto the top target. The box changed to a ring icon when it was on the target, which was clear feedback. Counter: 53.
10. Pressed D D D D L L U R D R U U U. This pushed box A right back into the right column, then up three times onto the second target. A "Level complete" dialog appeared: "Congratulations! Mission accomplished with 66 moves:" followed by the full move string, with "Continue with next level" and "Try again" buttons.
11. Waited 1 second and took a screenshot. The dialog was still showing; nothing else had changed.
12. Clicked "Continue with next level". Level 2 loaded (counter 0, level 2), with 2 boxes, 2 targets on the left and the player in the middle.
13. Quit the browser.

Notes: The controls were clear and responsive. The move counter and the on-target box icon gave good feedback. There were no bugs, and no inputs were dropped or registered twice. Level 1 is a real puzzle: one box must be parked temporarily to get past a corridor, which was satisfying to plan. There are no on-screen instructions apart from the "?" icon, which I did not open. Arrow keys worked as I expected. The header says "Novoban" while the welcome dialog says "Retroban", which is a small inconsistency. The solution text in the completion dialog is dense and hard to read.

## (c) Final answer

I played Retroban (version b) and solved Level 1 in 66 moves using only the arrow keys, then moved on to Level 2. Movement was instant and reliable, the move counter and the changed box icon on targets gave clear feedback, and the completion dialog worked properly. The level needed real planning (parking one crate so I could get past a corridor), which made it satisfying. Downsides: the visuals are very plain, there is no tutorial text, the header name does not match the game name, and the end-of-level move string is a hard-to-read block of text.

PLAY SUMMARY: I started the game and solved Level 1, a two-crate Sokoban puzzle, in 66 moves with the arrow keys. To do it I temporarily parked one crate in the lower area to free a corridor, then pushed both crates up the right column onto the targets. After the "Level complete" dialog I continued to Level 2 and confirmed it loaded.
ENGAGEMENT: 7 | The puzzle needed real planning and felt satisfying to solve, though the presentation is plain and has little flair.
FUNCTIONALITY: 9 | Controls were responsive and bug-free, with a clear move counter, an on-target indicator and a working level-complete flow; the only minor issues were the name mismatch and the dense solution text.
CONTINUE PLAYING: 7 | I would happily try a few more levels because the puzzles seem well designed, but the minimal presentation limits how long it would hold me.
