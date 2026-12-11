# Play log: gem-match_a_trial2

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
1. Start it: run `nohup python3 /home/claude/harness/server.py 9121 gem-match_a_trial2 > /tmp/gem-match_a_trial2.log 2>&1 &` then `sleep 4`.
2. Control it with `python3 /home/claude/harness/ctl.py 9121 <command>`:
   open URL | click X Y | key "ArrowLeft ArrowDown" | type TEXT | scroll DY | wait SECONDS | shot | quit
   Every command prints the path of a fresh 800x700 screenshot. Look at it with the Read tool before deciding your next action. Coordinates are pixels in that screenshot.
3. Interact ONLY through these commands and screenshots. Do not read the game's files, page source, or DOM, and do not use any other way to inspect the game.
4. When finished, run `python3 /home/claude/harness/ctl.py 9121 quit`.
5. Write a play log to /home/claude/logs/gem-match_a_trial2.md containing: (a) the full playtester instructions above, verbatim; (b) a numbered list of every action you took and what you saw after it; (c) your final answer, including the final block.
Then give your final answer (ending with the required block) as your reply.

## (b) Actions

Colors: B=blue, G=green, O=orange, P=purple, R=red, Y=yellow. Rows/cols 0-indexed from top-left of the 8x8 board.

1. Started browser, opened URL. Saw title "Gem Match", subtitle "Swap gems, line up three, trigger cascades.", Score 0 / Moves 20 / Best 0, and an 8x8 board of colored rounded gems. Board bottom is cut off at 700px height.
2. Scrolled down 200. Saw full 8x8 board plus status text "Swap adjacent gems to match three or more." (score panel now off-screen).
3. Clicked r1c2 (blue): a white selection outline appeared. Clicked r1c3 (orange): swap made OOO in row 1. Board cleared/refilled; status "Nice! Cascades scored points." No visible in-between animation in screenshots.
4. Swapped r2c2 (yellow) with r3c2 (orange) -> YYY in row 3. Cleared, cascades.
5. Swapped r6c5 (blue) with r6c6 (red) -> RRR in row 6. Large refill across the board.
6. Swapped r4c3 (red) with r4c4 (orange) -> vertical RRR in column 4. Scrolled up: Score 1190, Moves 16, Best 1190 (Best updates live).
7. Scrolled down; swapped r0c4 (blue) with r0c5 (green) -> BBB at top-right of row 0. Worked.
8. Swapped r2c5 (orange) with r3c5 (purple) -> vertical PPP in column 5. Worked.
9. Swapped r2c4 (blue) with r2c5 (green) -> intended 5 greens vertically in column 4. Cleared and refilled; no special gem or special message appeared.
10. Swapped r0c5 (purple) with r0c6 (orange) -> OOO in row 0. Worked.
11. Swapped r3c3 (blue) with r4c3 (orange) -> OOO in row 3. Worked.
12. Deliberately tried an invalid swap r0c0 (blue) with r0c1 (purple). Status: "No match — try another swap."; gems stayed in place.
13. Swapped r5c5 (blue) with r6c5 (yellow) -> YYY in row 5. Scrolled up: Score 1460, Moves 10. Noted the invalid swap had also consumed a move (9 valid + 1 invalid = 10 used).
14. Swapped r1c4 (green) with r2c4 (purple) -> GGG row 2. Score 1490, Moves 9 (+30 for a plain 3-match).
15. Swapped r1c6 (blue) with r1c7 (green) -> vertical BBB column 7. Score 1520, Moves 8.
16. Swapped r4c6 (purple) with r4c7 (yellow) -> vertical PPP column 7. Score 1560, Moves 7. Had to scan a lot to find this; board had few obvious moves.
17. Scrolled down to see rows 6-7; swapped r7c0 (red) with r7c1 (green) -> vertical RRR column 1. Worked.
18. Swapped r3c2 (purple) with r4c2 (blue) -> PPPP in row 4. Worked, no special effect visible.
19. Swapped r3c3 (orange) with r3c4 (yellow) -> vertical YYY column 3. Worked.
20. Swapped r1c1 (blue) with r2c1 (orange) -> OOO row 1. Worked.
21. Swapped r3c4 (orange) with r4c4 (red) -> RRR row 3. Worked.
22. Swapped r3c6 (red) with r3c7 (purple) -> PPP row 3. Worked.
23. Final move: swapped r3c4 (yellow) with r3c5 (red) -> vertical RRR column 4. Status: "Out of moves! Press New Board." Scrolled up: Score 1960, Moves 0, Best 1960.
24. Scrolled down further and found the "New Board" button below the board (only visible after scrolling).
25. Tried clicking two gems after game over: no selection, input locked (correct).
26. Clicked New Board: Score 0, Moves 20, Best 1960 retained, fresh board.
27. Quit browser.

## (c) Final answer

I played one full round of Gem Match (20 moves). Controls are simple click-to-select, click-to-swap with a clear white outline on the selected gem; every valid swap I tried registered correctly, the board refilled and cascaded, and the status line gave short feedback ("Nice! Cascades scored points.", "No match — try another swap.", "Out of moves! Press New Board."). Game-over locks input and New Board resets cleanly while keeping the Best score.

Frustrations: in the 800x700 window the score/moves panel and the bottom of the board/New Board button can't be seen together, so I had to scroll back and forth. Swaps/clears appeared essentially instant with no visible animation in my screenshots, so cascades were hard to follow — the board just changes. An invalid swap silently costs a move (the message doesn't say so). Matching 4 or 5 in a line produced no special gem or extra fanfare, and scoring felt uneven (first four moves gave ~1190 from cascades, later plain matches gave only +30-40). There are no levels, goals, or hints, so once moves run out there is little to chase beyond Best score; late in the round finding a move required careful scanning.

PLAY SUMMARY: I played a full 20-move round, making 19 valid swaps (rows and columns, including a 4-in-a-row and an attempted 5-in-a-column) and one deliberate invalid swap, ending with a score of 1960. I checked the game-over state, confirmed input locks, and pressed New Board, which reset score and moves while keeping Best at 1960.
ENGAGEMENT: 5 | The core match-3 loop is pleasant and big early cascades felt rewarding, but there are no special gems, goals, or levels, and later moves were flat +30 matches.
FUNCTIONALITY: 7 | Selection, swapping, matching, refilling, invalid-swap feedback, game-over lock, and reset all worked without bugs, but there is little visible animation, invalid swaps quietly cost a move, and the layout forces scrolling between the score and the board/New Board button.
CONTINUE PLAYING: 4 | It works fine for a quick round, but with no progression or special mechanics I would not feel much pull to play many more boards.
