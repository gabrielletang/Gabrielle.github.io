# Play log: water-sort_b_trial4

## (a) Playtester instructions (verbatim)

You are a playtester for a small web game. Your job is to judge the experience a human player would have.

Game: Water Sort
URL: https://gabrielletang.github.io/Gabrielle.github.io/ai-playtest-bonus/water-sort/b/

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

1. Started the browser and opened the URL. I saw a "WATER SORT" start overlay with short rules: tap a tube, then tap another to pour; you can only pour onto the same colour or into an empty tube; every deal is verified solvable. Below were the START button, then Mute, Home and English (language) buttons.
2. Clicked START. Level 1 has 5 tubes (3 filled with yellow/blue/red, 2 empty). The top of the screen shows Level 1, Moves 0 and Best "—". Undo and Restart are greyed out.
3. Clicked tube 1. It lifted up, glowed yellow and showed a small arrow. The selection is very clear.
4. Clicked tube 4 (empty). The yellow segment poured in and Moves went to 1. Undo and Restart became active.
5. Clicked tube 2 (red top) to try an invalid move.
6. Clicked tube 1 (blue top). The pour was refused: no move counted, tube 2 stayed selected, and there was no visible error message or shake in the screenshot.
7. Clicked tube 2 again to deselect it. That worked.
8–11. Poured tube 1's blue into tube 5, then tube 1's yellow into tube 4. Moves went to 3.
12–17. Poured tube 5's blue into tube 1, tube 2's two reds into tube 5 (both units moved in one pour), and tube 2's yellow into tube 4. Moves went to 6.
18. Clicked UNDO. The last pour was reverted and Moves went from 6 to 5. Undo works.
19–28. Redid that pour, then poured tube 1's blues into tube 2, tube 3's red into tube 5, tube 3's blue into tube 2 and tube 3's yellow into tube 4. Moves went to 10. The full blue and yellow tubes got a green "complete" outline. In my last two clicks of that batch I tried red onto the full yellow tube; it was rejected with no clear feedback.
29–31. Poured tube 3's red into tube 5. A "CLEARED!" overlay appeared with 2 of 3 stars, "Level 1 cleared in 11 moves", a "NEW RECORD!" badge, "Best: 11", and NEXT LEVEL and SHARE SCORE buttons. The 11 moves counted the move I had undone, so the undone move still counted.
32. Clicked NEXT LEVEL. The start overlay appeared again and said "No record yet — clear a level!" even though I had just set a record. This is confusing, possibly a bug, or the text may only refer to the new level.
33. Clicked START. Level 2 has 6 tubes and 4 colours (green, red, yellow, blue) with Best "—".
34–41. Made 4 pours: green into the empty tube 5, the second green onto it, yellow into the empty tube 6, and the second yellow onto it. Moves went to 4.
42–60. Made 9 more pours, consolidating blue into tube 3, yellow into tube 1, green into tube 5 and red into tube 2. Level 2 was cleared in 13 moves with 2 of 3 stars and a new record. My solution felt close to optimal, but I still got only 2 stars, and the game never explains how stars are earned.
61. Closed the browser with quit.

## (c) Final answer

What I noticed: the controls are simple and responsive. The selection highlight (lift, glow and arrow) is excellent, multi-unit pours work properly, and the green outline on completed tubes feels satisfying. Undo and Restart are clear. Weak points: an invalid pour gives no noticeable feedback and just leaves the tube selected. The star thresholds are never explained, and I got 2 stars even with an efficient solution. After NEXT LEVEL the start overlay comes back and says "No record yet" right after a record was set. The first two levels are very easy and there is no animation polish that I could notice in the screenshots.

PLAY SUMMARY: I started the game and cleared Level 1 (3 colours, 5 tubes) in 11 moves. Along the way I tested selecting and deselecting, an invalid pour and Undo. I then went to Level 2 (4 colours, 6 tubes) and cleared it in 13 moves, both times with 2 of 3 stars and a "new record".
ENGAGEMENT: 6 | The sorting puzzle is pleasant and the completion outlines and record badges feel rewarding, but the first levels are trivially easy and the challenge did not build up during my session.
FUNCTIONALITY: 7 | Tapping, pouring, Undo and level progress all worked reliably with clear selection highlighting, but invalid moves give no feedback, star rules are unexplained, and the "No record yet" start screen after a new record is confusing.
CONTINUE PLAYING: 6 | I would play a few more levels to see if it gets harder, but nothing so far pulls me in strongly.
