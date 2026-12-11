# Play log: gem-match_b_trial4

## (a) Playtester instructions (verbatim)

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

## (b) Actions and observations

1. Started browser, opened the URL. Saw "Gem Match" title, subtitle "Swap gems, line up three, trigger cascades.", Score 0 / Moves 30 / Best 0, and an 8x8 grid of six colored gems (red, green, blue, yellow, purple, orange). Bottom of board cut off at 800x700.
2. Scrolled down 200 to see the full 8x8 board plus a status line "Swap adjacent gems to match three or more."
3. Move 1: clicked purple gem (row 5, col 7) - white selection outline appeared - then clicked the adjacent orange gem. Three oranges in a row cleared, gems refilled instantly. Status: "Nice! Cascades scored points."
4. Move 2: swapped row 1 col 6 orange with yellow below to make a 4-in-a-row of yellows. Cleared. Scrolled up 120: Score 70, Moves 28 (30 + 40 for the 4-match).
5. Move 3: horizontal green 3-match in top row. Score 100, Moves 27.
6. Move 4: purple 3-match in top row. Score 130, Moves 26.
7. Move 5: vertical green 3-match in column 5 - vertical matches work. Score 160, Moves 25.
8. Move 6: purple 3-match in row 3 via vertical swap. Score 190, Moves 24.
9. Deliberately tried an invalid swap (bottom-left orange/purple). Board unchanged, moves stayed 24; after scrolling down saw message "No match - try another swap." Good feedback, no move penalty, but no swap-back animation.
10. Move 7: vertical orange 3-match in column 5. Status message again "Nice! Cascades scored points." (it shows this text for every match, even when no cascade seemed to happen).
11. Move 8: yellow 3-match in the bottom row. Several columns visibly shifted more than expected - a real cascade seemed to happen.
12. Move 9: vertical purple 3-match.
13. Move 10: vertical 4-match of reds in column 5. Scrolled up: Score 380, Moves 20.
14. Moves 11-14: blue vertical 3, red horizontal 3, orange vertical 4, yellow vertical 4. Several produced cascades (extra columns changing). Once, two green gems in the top row turned yellow after an unrelated red match - hard to tell what happened because there is no fall animation.
15. Moves 15-20: red horizontal 3, green horizontal 3, purple horizontal 4, green horizontal 3, yellow horizontal 3, red vertical 4.
16. Moves 21-25: green, orange, yellow horizontal 3s; purple vertical 3; green horizontal 4.
17. Moves 26-29: purple horizontal 3 in row 7, blue vertical 3, red vertical 3, purple horizontal 3. Valid moves became slightly harder to find but always existed.
18. Move 30: blue vertical 4 in column 2. Status: "Out of moves! Press New Board." Scrolled up: Score 1360, Moves 0, Best 1360.
19. Scrolled down: a "New Board" button sits under the status line (below the fold at default scroll). Clicked it: new board, Score 0, Moves 30, Best 1360 retained.
20. Quit browser.

Observations: click-to-select then click-to-swap is clear with a visible outline. Everything resolves instantly with no swap/fall/clear animation, so cascades are hard to see and the board just "jumps". The status message always says "Cascades scored points" regardless. The page does not fit in a 700px-tall viewport, so I had to scroll between score and board/status. Bottom row stayed unchanged most of the game since matches near the top don't affect it. No goal/target besides scoring as much as possible in 30 moves; no special gems for 4-matches.

## (c) Final answer

I played one full 30-move round of Gem Match, making 30 valid swaps (horizontal and vertical 3- and 4-matches, several triggering cascades) plus one deliberate invalid swap, finishing with 1360 points, then started a New Board. Controls (click a gem, click a neighbor) were intuitive and invalid swaps were rejected without costing a move, with a clear "No match" message. The main weaknesses were the complete lack of animation (gems teleport, cascades are hard to follow), a generic "Cascades scored points" message on every match, a layout that needs scrolling to see score and board together, and no goals or special gems to add depth.

PLAY SUMMARY: I played a full 30-move round, making 30 valid swaps (horizontal and vertical 3- and 4-matches, several triggering cascades) plus one deliberate invalid swap, and finished with 1360 points. When the game said "Out of moves", I pressed New Board, which reset the score and moves and kept the best score.
ENGAGEMENT: 5 | Matching and seeing the score climb is mildly satisfying, but with no animation, special gems or goals beyond a 30-move score it felt flat and repetitive.
FUNCTIONALITY: 7 | Selection, swapping, match detection, invalid-move rejection, move counting, end of game and New Board all worked, but the instant board changes make cascades hard to follow, the status text is generic, and the score and board don't fit on one screen.
CONTINUE PLAYING: 4 | It works fine, but there's little reason to play another round beyond trying to beat my best score.
