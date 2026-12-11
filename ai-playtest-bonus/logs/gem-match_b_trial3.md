# Play log: gem-match_b_trial3

## (a) Playtester instructions (verbatim)

```
You are a playtester for a small web game. Your job is to judge the experience a human player would have.

Game: Gem Match
URL: https://gabrielletang.github.io/Gabrielle.github.io/ai-playtest-bonus/gem-match/b/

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
1. Start it: run `nohup python3 /home/claude/harness/server.py 9130 gem-match_b_trial3 > /tmp/gem-match_b_trial3.log 2>&1 &` then `sleep 4`.
2. Control it with `python3 /home/claude/harness/ctl.py 9130 <command>`:
   open URL | click X Y | key "ArrowLeft ArrowDown" | type TEXT | scroll DY | wait SECONDS | shot | quit
   Every command prints the path of a fresh 800x700 screenshot. Look at it with the Read tool before deciding your next action. Coordinates are pixels in that screenshot.
3. Interact ONLY through these commands and screenshots. Do not read the game's files, page source, or DOM, and do not use any other way to inspect the game.
4. When finished, run `python3 /home/claude/harness/ctl.py 9130 quit`.
5. Write a play log to /home/claude/logs/gem-match_b_trial3.md containing: (a) the full playtester instructions above, verbatim; (b) a numbered list of every action you took and what you saw after it; (c) your final answer, including the final block.
Then give your final answer (ending with the required block) as your reply.

```

## (b) Action log

1. Started browser, opened the game URL. Saw "Gem Match" title, subtitle "Swap gems, line up three, trigger cascades.", Score 0 / Moves 30 / Best 0, an 8-column grid of six gem colours (board extends below the fold).
2. Clicked a red gem (row 1, col 3): a white selection outline appeared around it. Clicked adjacent green gem (col 4) to make G-G-G in row 1. Match cleared; Score 130, Moves 29, Best 130 (cascades added points).
3. Scrolled down 300px to see the full 8x8 board; status line under the board read "Nice! Cascades scored points." and a "New Board" button.
4. Swapped two gems vertically to make a blue row of 3 in row 6. Board refilled; valid.
5. Swapped in row 4 to make red R-R-R. Cleared.
6. Vertical swap to make purple P-P-P in row 4. Cleared.
7. Vertical swap in column 0 to make purple P-P-P in row 3. Cleared.
8. Horizontal swap to make a vertical yellow line in column 6. Cleared.
9. Vertical swap to make orange O-O-O in row 4. Cleared.
10. Horizontal swap to make vertical red line in column 6. Cleared.
11. Horizontal swap to make vertical red line in column 4. Cleared.
12. Horizontal swap to make vertical blue line in column 4. Cleared.
13. Horizontal swap to make red R-R-R in row 6. Cleared. (10 valid moves made.)
14. Scrolled back up: Score 1320, Moves 19, Best 1320. Noted moves dropped by 11 for 10 swaps, with no explanation shown.
15. Deliberately tried an invalid swap (top-left two gems, no match): gems did not change, no shake/message, move counter stayed 19. Invalid swaps are free but give no feedback.
16. Swap making yellow Y-Y-Y in row 2: Score 1500, Moves 18.
17. Swap making green G-G-G in row 3: Score 1530 (+30 for a plain 3-match), Moves 17.
18. Swap making vertical purple line in column 5: Score 1570, Moves 16.
19. Vertical swap making a 4-in-a-row of red in row 5: Score 1610 (+40), Moves 15. No special gem appeared for a 4-match.
20. Swap making orange O-O-O in top row: 1640, Moves 14.
21. Vertical swap making red vertical line in column 4: 1670, Moves 13.
22. Vertical swap making 4 blues in top row: 1770 (+100 incl. cascade), Moves 12.
23. Vertical swap in column 0 making red vertical line: 1800, Moves 11.
24. Vertical swap in column 0 making yellow vertical line: 1830, Moves 10.
25. Vertical swap making orange vertical line in column 2: 1860, Moves 9.
26. Horizontal swap making blue vertical line in column 1: 1950 (+90, cascade), Moves 8.
27. Horizontal swap making green G-G-G in row 2: 2100 (+150, cascade), Moves 7.
28. Horizontal swap making green G-G-G in top row: 2130, Moves 6.
29. Vertical swap making blue B-B-B in top row: 2160, Moves 5.
30. Horizontal swap making purple P-P-P in top row: 2190, Moves 4.
31. Horizontal swap making orange vertical line in column 5: 2280 (+90), Moves 3.
32. Vertical swap making blue B-B-B in top row: 2310, Moves 2.
33. Horizontal swap making purple P-P-P in top row: 2340, Moves 1.
34. Horizontal swap making red vertical line in column 3: Score 2370, Moves 0, Best 2370.
35. Scrolled down: status line now "Out of moves! Press New Board." Round over.
36. Tried another swap after game over: board unchanged (input locked, as expected).
37. Quit the browser.

Notes while playing: Controls (click gem, click neighbour) were obvious and the selection outline was clear. Matching was reliable. Downsides: the 8x8 board does not fit in an 800x700 window, so I had to scroll between seeing the score and the bottom rows/status message; resolution is fast with little visible animation, so cascades are hard to follow; invalid swaps give no feedback; plain 3-matches only score 30 and 4-matches give no special gem, so there is little strategy beyond finding any match; one unexplained extra move deduction early on (30 -> 19 after 10 swaps). No goal or target score beyond beating Best.

## (c) Final answer

I played a full round of Gem Match (30 moves) until "Out of moves!", finishing with 2370 points. Clicking a gem and then a neighbour worked every time, and the selection outline made it clear what was picked. But the game is thin: there is no target score or level goal, 4-matches don't create special gems, and plain 3-matches score only 30, so most of the score comes from luck with cascades. Smaller problems: the board doesn't fit on one screen at 800x700, invalid swaps get no feedback, and early on the move counter dropped by one more than the number of swaps I made.

PLAY SUMMARY: I played one full 30-move round of Gem Match by clicking a gem and then an adjacent gem to make 3- and 4-gem lines, and I tried one invalid swap on purpose. My score went from 0 to 2370, with several cascades along the way, until the game showed "Out of moves! Press New Board." I scrolled up and down during play because the board and status line did not fit on one screen.
ENGAGEMENT: 5 | Matching and seeing cascades add points is mildly satisfying, but with no goal, no special gems and little visible animation it soon felt repetitive.
FUNCTIONALITY: 7 | Selecting, swapping, matching, refilling and the game-over lock all worked reliably, but invalid swaps get no feedback, the board needs scrolling, and the move counter once dropped by an extra move without explanation.
CONTINUE PLAYING: 4 | Beating my best score with "New Board" is the only reason to play again, and that isn't enough to keep me going for long.
