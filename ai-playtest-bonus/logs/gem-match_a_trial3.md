# Play log: gem-match_a_trial3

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

## (b) Actions taken

1. Started browser, opened URL. Saw "Gem Match" title, tagline "Swap gems, line up three, trigger cascades.", Score 0 / Moves 20 / Best 0, an 8x8 board of 6 colors (green, yellow, purple, orange, blue, red). Board extends below the 700px viewport.
2. Scrolled down 300. Saw rest of board, hint text "Swap adjacent gems to match three or more." and a "New Board" button.
3. Clicked a green gem (row 4, col 4). It got a white selection outline - clear feedback.
4. Clicked the adjacent red gem to its right. Swap made a red triple; board refilled. Message: "Nice! Cascades scored points."
5. Scrolled up 130 to see score + board together. Score 90, Moves 19, Best 90 (cascades happened).
6. Swapped green/yellow in row 5 to make a yellow triple. Score 240, Moves 18.
7. Swapped vertically to make a 4-in-a-row green. Score 280, Moves 17 (only +40; scoring appears to be ~10 per gem, no special bonus or special gem for a 4-match).
8. Swapped to make a 4-in-a-row purple. Score 320, Moves 16.
9. Swapped to make a vertical green triple. Score 350, Moves 15.
10. Tried a deliberately invalid swap (purple/red in top row). Gems did not swap, no move consumed (Moves stayed 15).
11. Scrolled down: message read "No match — try another swap." Good feedback, but it sits below the board, off-screen at my scroll position.
12. Scrolled up 200 (overshot slightly), clicked two gems that were now a non-matching pair; nothing happened, no move lost.
13. Swapped to make a red 4-in-a-row. Score 470, Moves 14.
14. Swapped to make a vertical orange triple. Score 500, Moves 13.
15. Swapped to make a blue triple. Score 550, Moves 12.
16. Swapped to make a purple triple. Score 580, Moves 11.
17. Swapped to make a vertical orange triple. Score 670, Moves 10.
18. Swap that created a yellow 4-row plus a red triple simultaneously, with cascades. Score 950 (+280), Moves 9 - most satisfying move.
19. Swapped to make a purple triple with cascade. Score 1130, Moves 8.
20. Scrolled down 70 so all 8 rows plus score fit in view. Swapped to make a green triple. Score 1160, Moves 7.
21. Swapped to make a yellow 4-in-a-row. Score 1260, Moves 6.
22. Swapped to make an orange triple. Score 1290, Moves 5.
23. Swapped to make a vertical orange triple. Score 1320, Moves 4.
24. Swapped to make a red triple in the top row. Score 1350, Moves 3.
25. Swapped to make a vertical yellow triple. Score 1380, Moves 2.
26. Swapped to make a vertical red triple. Score 1410, Moves 1.
27. Final swap: purple triple in top row with cascade. Score 1500, Moves 0, Best 1500.
28. Scrolled down: message "Out of moves! Press New Board." Tried a swap - board locked, nothing happened (correct).
29. Clicked "New Board". Fresh board, Score 0, Moves 20, Best 1500 retained.
30. Quit browser.

Observations: controls (click-click swap) were clear with a visible selection ring; invalid swaps rejected without penalty; scoring, move counter and best score all worked. No bugs seen. Downsides: swap/clear/fall happened essentially instantly in my screenshots, so there was little visible animation or "juice"; 4-matches give no special gem or bonus; status message is below the board and needs scrolling at 800x700; no levels/goals beyond maximizing score in 20 moves.

## (c) Final answer

I played one full 20-move round of Gem Match, finishing with 1500 points. The game is a clean, working, bare-bones match-3. Click-to-select, click-to-swap is obvious, the selected gem gets a clear outline, invalid swaps are rejected without costing a move ("No match — try another swap."), cascades score correctly, the end-of-round lock and "Out of moves!" message work, and New Board resets while keeping Best. I found no bugs. The weak points are depth and feel. Matches and refills look nearly instant, with little animation. Matching 4 gives no special gem or bonus beyond its per-gem points. There is no level goal beyond score. At an 800x700 window the status message sits below the board, so I had to scroll to read the feedback. The best moment was a double match with cascades worth +280.

PLAY SUMMARY: I played a full 20-move round on the 8x8 board by clicking one gem and then an adjacent one to swap them, making mostly 3- and 4-in-a-row matches and finishing with 1500 points. I also tested an invalid swap, which was rejected without using a move, and checked that the board locks at 0 moves. Last, I confirmed that New Board resets the round and keeps the best score.
ENGAGEMENT: 5 | Cascades and the occasional big combo are briefly satisfying, but there are no special gems, goals or visible animation, so it soon feels repetitive.
FUNCTIONALITY: 8 | Everything worked without bugs, with clear selection, rejection of invalid swaps and correct scoring and end states, though the feedback text sits below the board and the matches give little visual feedback.
CONTINUE PLAYING: 4 | Trying to beat 1500 has some pull, but with no progression or variety I would likely stop after a round or two.
