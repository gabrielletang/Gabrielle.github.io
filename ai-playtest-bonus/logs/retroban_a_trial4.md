# Play log: retroban_a_trial4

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

## (b) Actions

1. Started browser and opened the URL. Saw a "Welcome to Retroban!" modal with a "Click to start" button over a dimmed level; header reads "Novoban 0 1" (level set name, move counter, level number); bottom toolbar with prev-level, restart, menu, help, undo, next-level icons.
2. Clicked "Click to start". Level 1 shown: red brick walls, two orange boxes, two green X targets in the top-right column, white pixel-art player at bottom. Spent a moment mapping the level; it is a real puzzle (lower and upper areas linked by two narrow passages that boxes can block).
3. Keys Up x4, Left x2, Down: walked to the top and pushed the upper box down one row. Move counter 7. Movement was instant and accurate.
4. Keys Left, Down, Right, Right: pushed that box right along the middle row to below the targets. Counter 11.
5. Keys Left, Up, Up, Right, Right, Down, Down, Down: circled to above the box and pushed it down into the lower area to clear the way. Counter 19.
6. Keys Right, Down, Left, Down, Left, Left, Up, Up: shifted the first box left, then pushed the second box up the left column to the middle row. Counter 27.
7. Keys Down, Down, Right x2, Up x5, Left x2, Down, Left, Down, Right, Right: long walk around the loop, then pushed the second box right to below the targets. Counter 43.
8. Keys Left, Down x3, Right x2, Up x4: walked back underneath and pushed the box up onto the top target. The box turned into a "box on target" sprite (green marks). Counter 53.
9. Keys Down x4, Left x2, Up, Right, Down, Right, Up x3: pushed the remaining box right then up onto the second target. A "Level complete" modal appeared: "Congratulations! Mission accomplished with 66 moves:" followed by the full move string (UUUULLDLDRRL...), with "Continue with next level" and "Try again" buttons.
10. Clicked "Continue with next level". Level 2 loaded (counter 0, level 2): two boxes, two targets on the left.
11. Pressed Left (counter 1, player moved), then clicked the undo icon in the toolbar: player returned and counter reset to 0. Undo works.
12. Quit the browser.

Notes: arrow-key controls are instantly obvious and responsive; the move counter is a nice touch but its dim grey on dark grey is hard to read. The header says "Novoban" while the welcome says "Retroban", a small naming inconsistency. No sound or animation, but the box-on-target sprite change and completion modal give clear feedback. Level 1 was a satisfying puzzle needing real planning (a box has to be parked temporarily in the lower area). No bugs encountered.

## (c) Final answer

I played Retroban, a retro pixel-art Sokoban. Controls (arrow keys) were obvious and responsive, the level-1 puzzle needed real planning, and the game gave clear feedback: the box sprite changes on a target and a completion modal shows the move count and solution string. Minor issues: the low-contrast move counter, the "Novoban" / "Retroban" name mismatch, and no animation or sound. Undo and level progression worked.

PLAY SUMMARY: I started the game and solved level 1 (two boxes, two targets) in 66 moves; it took parking one box temporarily in the lower area so I could get the other box around. The game showed a "Level complete" modal with my move string, I continued to level 2, made a move and tested the undo button, which reverted it correctly.
ENGAGEMENT: 7 | The level was a genuinely clever little puzzle that rewarded planning, though the presentation is plain with no animation or sound.
FUNCTIONALITY: 8 | Controls, collision, target detection, undo and level progression all worked flawlessly, with only small clarity issues like the hard-to-read move counter and an inconsistent game name.
CONTINUE PLAYING: 7 | Solving level 1 felt satisfying and level 2 looked inviting, so I would happily play a few more levels.
