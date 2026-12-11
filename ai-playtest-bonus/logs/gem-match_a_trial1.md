# Play log: gem-match_a_trial1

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
1. Start it: run `nohup python3 /home/claude/harness/server.py 9113 gem-match_a_trial1 > /tmp/gem-match_a_trial1.log 2>&1 &` then `sleep 4`.
2. Control it with `python3 /home/claude/harness/ctl.py 9113 <command>`:
   open URL | click X Y | key "ArrowLeft ArrowDown" | type TEXT | scroll DY | wait SECONDS | shot | quit
   Every command prints the path of a fresh 800x700 screenshot. Look at it with the Read tool before deciding your next action. Coordinates are pixels in that screenshot.
3. Interact ONLY through these commands and screenshots. Do not read the game's files, page source, or DOM, and do not use any other way to inspect the game.
4. When finished, run `python3 /home/claude/harness/ctl.py 9113 quit`.
5. Write a play log to /home/claude/logs/gem-match_a_trial1.md containing: (a) the full playtester instructions above, verbatim; (b) a numbered list of every action you took and what you saw after it; (c) your final answer, including the final block.
Then give your final answer (ending with the required block) as your reply.

## (b) Actions and observations

1. Started browser server and opened the game URL. Saw "Gem Match" title, subtitle "Swap gems, line up three, trigger cascades.", Score 0 / Moves 20 / Best 0, and the top six rows of a gem grid (rest below the fold).
2. Clicked row0 col2 (orange): it got a white selection outline. Clicked row0 col3 (blue) to swap; blue line of 3 cleared. Score 30, Moves 19, Best 30.
3. Scrolled down 300px: board is 8x8; under it a status line "Nice! Cascades scored points." and a "New Board" button. Score/moves now scrolled off-screen.
4. Swapped row2 col6/col7 to make three oranges; cleared and refilled.
5. Swapped row6 col6/col7 to make three reds; large cascade reshuffled much of the board.
6. Swapped row5 col0/col1 to make a vertical line of four yellows in col0; cleared.
7. Swapped row5 col6/col7 to make vertical reds in col7; cleared.
8. Swapped row2 col6/col7 for three reds horizontally; cleared.
9. Swapped row4 col6/col7 for vertical purples in col6; cleared.
10. Swapped row4 col7 with row5 col7 to make an L/T of greens (horizontal + vertical); cleared with cascade.
11. Swapped row1 col6/col7 for three blues; cleared.
12. Swapped row6 col2 with row7 col2 for three oranges; cleared.
13. Scrolled up: Score 940, Moves 10, Best 940.
14. Tried a deliberately invalid swap (row3 col0 with col1): no visible animation, moves stayed 10. Scrolling down showed status "No match — try another swap." (message is below the board, not visible while looking at the score).
15. Swapped row2 col4/col5 for three oranges; cleared.
16. Swapped row1 col7 with row2 col7 for three reds; cleared.
17. Swapped row1 col3 with row2 col3 for three yellows; cleared.
18. Swapped row1 col1 with row2 col1 for three greens; cleared.
19. Swapped row1 col4 with row2 col4 for three blues; cleared.
20. Swapped row3 col6 with row4 col6 for three oranges; cleared.
21. Swapped row4 col5/col6 for three yellows; cleared.
22. Swapped row1 col7 with row2 col7 for three reds; cleared.
23. Swapped row4 col5 with row5 col5 for three purples; cleared.
24. Final move: swapped row5 col3/col4 for vertical reds in col3. Status changed to "Out of moves! Press New Board." Scrolled up: Score 1650, Moves 0, Best 1650.
25. Quit the browser.

Notes: Click-to-select then click-adjacent-to-swap is intuitive, with a clear white selection ring. Matches resolve quickly and cascades are frequent, but animations are minimal (board just changes), so it is hard to see what cleared or how many points a move earned. On an 800x700 window the score/moves panel and the status message/New Board button cannot be seen at the same time as the whole board, requiring scrolling. No bugs encountered; invalid swaps correctly cost no move. Only one mode: 20 moves, chase score; no goals/levels or special gems observed.

## (c) Final answer

I played one full 20-move round of Gem Match, ending with 1650 points. Controls (click a gem, then click a neighbor) were clear and reliable, invalid swaps were rejected without costing a move, and the game-over state was signposted. Weaknesses: little visual juice (no visible clear/fall animation or per-move point popups), the 8x8 board doesn't fit with the HUD in a 700px-tall window, so the score and the status text are never visible together, and there is no objective beyond raw score, which makes the round feel samey.

PLAY SUMMARY: I played a complete 20-move round, making 20 valid three-or-four-in-a-row swaps (including a vertical four and an L-shaped double match) plus one deliberate invalid swap, and finished with 1650 points when the game showed "Out of moves! Press New Board." Cascades fired often and scores climbed steadily (30 after move 1, 940 at the halfway point).
ENGAGEMENT: 5 | The core match-3 loop and frequent cascades are mildly satisfying, but with no goals, special gems or visible clear animations each move felt much the same.
FUNCTIONALITY: 7 | Selection, swapping, invalid-move rejection, scoring and the out-of-moves end state all worked without bugs, though feedback is subtle and the layout forces scrolling between the board, score and status message.
CONTINUE PLAYING: 4 | It works fine, but a plain score chase with little feedback didn't give me much reason to start another board.
