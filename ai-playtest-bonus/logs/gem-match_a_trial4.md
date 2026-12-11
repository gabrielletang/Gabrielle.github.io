# Play log: gem-match_a_trial4

## (a) Playtester instructions (verbatim)

You are a playtester for a small web game. Your job is to judge the experience a human player would have.

Game: Gem Match
URL: https://gabrielletang.github.io/Gabrielle.github.io/ai-playtest-bonus/gem-match/a/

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
1. Start it: run `nohup python3 /home/claude/harness/server.py 9137 gem-match_a_trial4 > /tmp/gem-match_a_trial4.log 2>&1 &` then `sleep 4`.
2. Control it with `python3 /home/claude/harness/ctl.py 9137 <command>`:
   open URL | click X Y | key "ArrowLeft ArrowDown" | type TEXT | scroll DY | wait SECONDS | shot | quit
   Every command prints the path of a fresh 800x700 screenshot. Look at it with the Read tool before deciding your next action. Coordinates are pixels in that screenshot.
3. Interact ONLY through these commands and screenshots. Do not read the game's files, page source, or DOM, and do not use any other way to inspect the game.
4. When finished, run `python3 /home/claude/harness/ctl.py 9137 quit`.
5. Write a play log to /home/claude/logs/gem-match_a_trial4.md containing: (a) the full playtester instructions above, verbatim; (b) a numbered list of every action you took and what you saw after it; (c) your final answer, including the final block.
Then give your final answer (ending with the required block) as your reply.

## (b) Actions and observations

Colors: P=purple, Y=yellow, O=orange, B=blue, R=red, G=green. Rows/cols 0-indexed.

1. Started server, opened URL. Saw "Gem Match" title, subtitle "Swap gems, line up three, trigger cascades.", Score 0 / Moves 20 / Best 0, an 8x8 grid of glossy colored tiles (only top 6 rows visible in the 700px viewport).
2. Clicked red gem (r4,c2): a white outline appeared around it (selection highlight, clear).
3. Clicked green gem above it (r3,c2) to swap -> row 3 got R R R. Match cleared instantly; Score 30, Moves 19, Best 30. No visible swap/fall animation, the board simply changed.
4. Scrolled down 300px: saw bottom rows, status text "Nice! Cascades scored points." and a "New Board" button. Score/moves panel is now out of view.
5. Swapped orange (r7,c0) up with red (r6,c0) -> O O O in row 6. Cleared, cascade-style message persisted.
6. Swapped green (r4,c4) into row 5 to make 5 greens in a row. Cleared instantly; no special gem or special effect for a 5-match.
7. Swapped blue (r3,c1) up into row 2 to make 4 blues. Cleared.
8. Scrolled back up: Score 170, Moves 16.
9. Swapped yellow/purple in row 1 (c0<->c1) to make a vertical 4 yellows in column 1. Score 210 (+40), Moves 15.
10. Swapped red (r2,c4) with orange (r3,c4) to make 4 oranges in row 2. Score 250, Moves 14.
11. Swapped orange (r0,c4) with blue (r0,c5) -> B B B in row 0. Score 280, Moves 13.
12. Deliberately tried an invalid swap (r0,c0 yellow with r0,c1 red). Nothing visibly happened at the top; move count stayed 13. After scrolling down, saw message "No match — try another swap." (good feedback, but out of view while looking at the score).
13. Scrolled down; swapped red (r7,c2) up into row 6 making 4 reds. Cleared.
14. Swapped red/green in row 3 (c2<->c3) making G G G. Cleared.
15. Swapped purple/blue in row 1 (c0<->c1) making P P P. Cleared.
16. Swapped orange/red in row 3 (c4<->c3) making a vertical R R R in column 4. Cleared.
17. Swapped yellow (r5,c2) up into row 4 making 4 yellows. Cleared.
18. Swapped orange (r3,c1) down into row 4 making O O O. Cleared; scrolled up: Score 690, Moves 7 (cascades had added a lot).
19. Swapped yellow/orange in row 2 (c0<->c1) for a vertical 4 yellows in column 1. Score 730, Moves 6.
20. Swapped orange/blue in row 0 (c5<->c6) for B B B. Score 760, Moves 5.
21. Swapped green (r3,c5) up into row 2 for G G G. Score 790, Moves 4.
22. Swapped red/blue in row 0 (c5<->c6) for B B B. Score 820, Moves 3.
23. Swapped orange (r0,c5) down into row 1 for O O O. Score 910, Moves 2.
24. Swapped blue/red in row 3 (c6<->c7) for vertical R R R in column 6. Score 1020, Moves 1.
25. Swapped yellow (r4,c3) with green (r5,c3) for vertical G G G in column 3. Score 1050, Moves 0, Best 1050.
26. Scrolled down: message "Out of moves! Press New Board." Tried a swap: input correctly ignored.
27. Clicked "New Board": fresh board, Score 0, Moves 20, Best stays 1050.
28. Quit browser.

Notes: controls (click gem, click neighbor) are intuitive and the selection highlight is clear. Matches/cascades resolve instantly with no animation, so it is hard to see what happened or appreciate cascades. Feedback text sits below the board, out of view at this window size together with the score. No special gems, combos display, or level goals; only a 20-move score attack. No bugs found.

## (c) Final answer

I played one full 20-move round of Gem Match (final score 1050), made 20 valid swaps including several 4- and 5-in-a-row matches, tested an invalid swap, confirmed the game locks at 0 moves, and started a new board.

What worked: click-to-select / click-to-swap is immediately understandable, the selected gem gets a clear white outline, invalid swaps don't cost a move and show "No match — try another swap.", the move counter/score/best update correctly, the game ends cleanly with "Out of moves! Press New Board." and New Board resets while keeping Best.

What hurt: there's no swap, clear, or falling animation, so the board just snaps to a new state and cascades (which clearly happen, given the score jumps) are invisible. 4- and 5-matches feel identical to 3-matches (no special gems or celebration). The status message sits under the board, so at an 800x700 window you can't see it and the score at the same time. The only goal is to score high within 20 moves, so there's little sense of progression.

PLAY SUMMARY: I played one full 20-move round, making 20 valid swaps (several 4- and a 5-in-a-row) and finishing with 1050 points. I also tried an invalid swap (rejected with a message, no move spent), checked that input locks at 0 moves, and used New Board to reset.
ENGAGEMENT: 5 | The core match-3 loop is pleasant and score jumps from cascades are satisfying, but no animations, special gems, or goals make it feel flat and samey.
FUNCTIONALITY: 7 | Everything worked without bugs and with clear selection and end-state feedback, but the lack of swap/fall animation and feedback text placed off-screen below the board reduce clarity.
CONTINUE PLAYING: 4 | Once one round is done there's little reason to replay beyond beating the best score, since nothing new appears.
