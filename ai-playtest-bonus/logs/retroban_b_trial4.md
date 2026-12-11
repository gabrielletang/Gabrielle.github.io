# Play log: retroban_b_trial4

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

## (b) Actions and observations

1. Started browser and opened URL -> "Welcome to Retroban!" modal with "Click to start"; header "Novoban 0 1" (moves, level), toolbar icons at bottom (prev, restart, menu, help, undo, next).
2. Clicked "Click to start" -> Level 1: red brick walls, 2 yellow boxes, 2 green X targets in the right column, white player sprite.
3. Keys Up Up Left -> player moved 3 cells; move counter 3. Arrow controls responsive.
4. Keys Left Left Up Right Right -> walked to left of upper box, but the two Right pushes were blocked by a wall cell I had misread; counter showed 6 (blocked moves not counted, no feedback on blocked push). Realized the level needs real planning (wall beside the box, bottom box can only move vertically).
5. Planned a solution: park the upper box in the bottom area, bring the lower box to the top target first, then bring the parked box back.
6. Keys Down Right Right Right Up Up Left Left Down -> walked around via top row and pushed upper box down one; counter 15.
7. Keys Left Down Right Right -> pushed that box right along the middle row to below the targets; counter 19.
8. Keys Left Up Up Right Right Down Down Down -> looped around top and pushed the box down into the lower area; counter 27.
9. Keys Right Down Left -> pushed it left to park it next to the other box; counter 30.
10. Keys Down Left Left Up Up -> pushed the lower-left box up two cells into the middle row; counter 35.
11. Long walk (16 keys) around through the top to the left side and pushed the box right twice to under the targets; counter 51.
12. Keys Left Down Down Down Right Right Up Up Up Up -> went around the bottom and pushed it up onto the top target; box sprite changed to a ringed "on target" icon; counter 61.
13. 12 keys -> walked down, pushed the parked box right, then up twice; counter 73.
14. Up -> last box on target; "Level complete" modal: "Congratulations! Mission accomplished with 74 moves:" plus the full move string, with "Continue with next level" and "Try again" buttons.
15. Clicked "Continue with next level" -> Level 2 loaded (counter 0, level 2), new layout with 2 boxes and 2 targets on the left.
16. Keys Right Down Left Left -> pushed lower box left onto its target (ring icon); counter 4.
17. Clicked undo icon in toolbar -> box stepped back off the target, counter 3. Undo works.
18. Quit browser.

## (c) Final answer

Retroban is a clean, classic Sokoban. Arrow-key controls responded right away and the move counter updated correctly. Boxes on targets changed their icon. The level-complete dialog gave the move count and a replay string. Undo and level advance both worked. Level 1 was a real puzzle: the obvious approach ran into a wall, and I had to work out a park-and-reroute plan. Solving it felt satisfying. The downsides: a blocked push gives no feedback at all, the header label "Novoban" doesn't match the "Retroban" title and isn't explained, the move/level numbers have no labels, and the toolbar icons have no tooltips I could see. Also, walking the long routes between pushes takes a lot of key presses.

PLAY SUMMARY: I started the game and solved Level 1 in 74 moves. The level needed a plan: I parked one box in the lower area, put the other box on the top target, then brought the parked box back. I moved on to Level 2, pushed one box onto its target, and checked that the on-screen undo button reversed the move.
ENGAGEMENT: 7 | Level 1 was a well-designed small puzzle that forced real planning, and solving it was satisfying, though the visuals and presentation are plain.
FUNCTIONALITY: 8 | Controls, move counting, on-target feedback, the completion dialog, level advance and undo all worked without bugs, but blocked moves give no feedback and the "Novoban" header and unlabeled numbers are a bit confusing.
CONTINUE PLAYING: 7 | The levels seem thoughtfully made and undo makes experimenting painless, so I'd happily play a few more levels.
