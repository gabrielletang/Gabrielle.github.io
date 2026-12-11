# Play log: 2048_a_trial5

## (a) Playtester instructions (verbatim)

You are a playtester for a small web game. Your job is to judge the experience a human player would have.

Game: 2048
URL: https://gabrielletang.github.io/Gabrielle.github.io/ai-playtest-bonus/2048/a/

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

1. Started browser server; opened the URL (shot_001). Saw title "2048 by HANAZAR", six stat boxes (Score, Best·All, Moves, Pts/Move, Play Time, Win Moves), buttons Undo (Z) [greyed], Watch AI, New Game, size selectors 3x3 / 4x4 (selected) / 5x5. The board sits below the fold in an 800x700 window; only its top edge was visible.
2. Scrolled down 400 px (shot_002). Board fully visible with two 2-tiles; "How to play" text below: arrow keys or swipe, equal tiles merge.
3. ArrowRight (shot_003): tiles slid right, new 2 spawned. Page did not scroll on arrow keys (good).
4. ArrowDown (shot_004): two 2s merged into a 4. Tile color changed for 4.
5-6. ArrowDown, ArrowRight (shot_005-006): 4+4 merged into an orange 8 in the bottom-right corner.
7-8. ArrowRight, ArrowDown (shot_007-008): building around the corner.
9-11. ArrowRight, ArrowDown, ArrowRight (shot_009-011): column of 4s formed on the right.
12. ArrowDown (shot_012): 4+4 -> 8, two 8s stacked.
13. ArrowDown (shot_013): 8+8 -> 16 in corner.
14-15. ArrowDown x2 (shot_014-015): bottom row became 2,2,8,16.
16. ArrowRight (shot_016): 2+2 -> 4; bottom row 4,8,16.
17. Scrolled up (shot_017): Score 68, Best 68, Moves 14, Pts/Move 4, Play time 00:45. Undo button now active. Stats update correctly.
18. Pressed "z" (shot_018): Undo worked; score dropped to 64, moves 13, board reverted. Undo button then greyed out and its label lost "(Z)" — appears to be a single-step undo.
19. Scrolled back down; R, D, R, D batch (shot_019-020): bottom row 8,8,16.
20-21. ArrowRight x2 (shot_021-022): chained 8+8=16, 16+16=32 in corner.
22-24. Down, Down, Right (shot_023-025).
25. Batch D,R,D,R,D,R (shot_026): board building; 8 and 16 near corner.
26. Batch D,R,D,R,D,R (shot_027): two 8s in col 3.
27-28. Down, Right (shot_028-029): 8+8 -> 16; bottom row 2,4,16,32.
29. Batch of 8 D/R presses (shot_030): little change - most presses were no-ops because the board was locked in down/right. No visual feedback for an invalid move.
30. ArrowLeft (shot_031) to free the board.
31-32. Down, Right (shot_032-033): col 1 4+4 -> 8.
33-34. Down, Right (shot_034-035): 16+16 -> 32 then 32+32 -> 64 in the corner (white text on dark red; satisfying).
35-37. Right, Right, Down (shot_036-038).
38. Batch R,D,R,D,R,D (shot_039): bottom row 2,8,8,64.
39-40. Right x2 (shot_040-041): 8+8 -> 16.
41-42. Down x2 (shot_042-043): 16+16 -> 32 next to 64.
43-45. Right, Down, Right (shot_044-046).
46. Batch of 8 D/R (shot_047): board stuck for down/right again; nothing changed.
47. ArrowUp (shot_048) to unstick, keeping 64 in corner.
48-49. Down, Right (shot_049-050).
50. Batch R,D,R,D (shot_051): stuck again.
51-52. Left, Down (shot_052-053).
53-55. Down, Right, Down (shot_054-056).
56. Right (shot_057). 57. Down (shot_058): 4+4 -> 8. 58. Right (shot_059): 8+8 -> 16.
59. Batch R,D,R,D (shot_060). 60-61. Right, Down (shot_061-062).
62-63. Left, Down (shot_063-064): bottom row 2,32,32,64.
64-65. Right x2 (shot_065-066): 32+32=64, then 64+64 = 128 (yellow tile) in the corner.
66-69. D,R,D,R (shot_067-070). 70-71. Right, Down (shot_071-072).
72-74. Right, Down, Right (shot_073-075): 16+16 -> 32 above 128.
75-78. R,D,R,D (shot_076-079). 79-80. Down, Right (shot_080-081).
81-83. Right, Down, Right (shot_082-084): bottom row became messy (4,16,2,128).
84. Batch R,D,R,D (shot_085). 85-86. Right x2 (shot_086-087). 87. Down (shot_088). 88-89. Right x2 (shot_089-090). 90-91. Right, Down (shot_091-092). 92-94. Right, Right, Down (shot_093-095).
95. Batch R,D,R,D,L,D,R,D (shot_096): 32,32 side by side.
96-97. Right, Down (shot_097-098): 32+32 -> 64 above the 128.
98. Batch of 8 mixed (shot_099). 99. Batch of 8 mixed (shot_100).
100-102. Down, Right, Down (shot_101-103).
103. Batch of 8 mixed (shot_104): my blind batching pulled a 64 out of position.
104-105. Down, Right (shot_105-106). 106-107. Right, Left (shot_107-108).
108-109. Down x2 (shot_109-110): 16+16 -> 32 in bottom-left.
110. Batch R,D,R,D (shot_111). 111. Batch of 8 (shot_112). 112. Batch of 8 (shot_113). 113. Batch of 10 (shot_114): board nearly full.
114-115. Right x2 (shot_115-116): 16+16 -> 32.
116-117. Down x2 (shot_117-118): 32+32 -> 64, 64+64 -> second 128 tile; two 128s on bottom row separated by a 4.
118. Batch of 10 mixed (shot_119). 119-120. Right x2 (shot_120-121). 121. Batch of 12 mixed (shot_122): 128s now diagonal, board full.
122. Batch of 10 mixed (shot_123): "Game over" overlay with "Try again" button. Overlay is fully opaque, so the final board cannot be seen.
123. Scrolled up (shot_124): Score 2416, Best·All 2416, Moves 205, Pts/Move 11, Play time 05:29, Win moves "—". Undo greyed. The 205 move count seemed higher than my count of effective moves, so it may include no-op key presses, though I could not confirm this.
124. Scrolled down, clicked "Try again" (shot_125-126): fresh board with two 2s; restart works.
125. Quit browser.

## (c) Final answer

I played one full round of 4x4 2048 with the arrow keys, from the start to Game over. I kept my largest tiles in the bottom-right corner and pressed Left or Up only when the board was stuck. I made two 128 tiles and finished with 2416 points (the counter showed 205 moves, play time 5:29). I also tried Undo (Z) once, and I used "Try again" after the game ended.

What worked well: the controls responded right away. Merges were correct, including single-merge-per-move rules. The colors for each tile value were easy to tell apart, and the warm palette looks clean. The stat panel updated in real time (score, best, moves, points per move, timer), and the undo/restart flow worked.

Problems:
- In an 800x700 window the board starts below the fold, so I had to scroll to see it. I then had to scroll back up to check the score, because the board and the stats never fit on screen together.
- An invalid move gives no feedback at all.
- Undo allows only one step.
- The Game over overlay is fully opaque, so I couldn't look at my final board.
- The move counter may count no-op key presses, but I couldn't confirm this.

It is the standard 2048 loop. It's satisfying, but nothing new beyond the extra stats, Watch AI and the board-size options.

PLAY SUMMARY: I played a full 4x4 round from start to Game over with the arrow keys, keeping my big tiles in the bottom-right corner. I made two 128 tiles and finished with 2416 points (5:29 of play). I also tried the one-step Undo (Z) and restarted with "Try again".
ENGAGEMENT: 7 | Chaining merges into the corner and seeing the tiles change color is satisfying, but it's the familiar 2048 loop with no new twist.
FUNCTIONALITY: 7 | Controls, merges, stats, undo and restart all worked, but the board starts below the fold away from the score, invalid moves give no feedback, and the opaque Game over screen hides the final board.
CONTINUE PLAYING: 6 | I'd play another round or try 5x5 to beat 2416, but the layout and the lack of novelty limit how long I'd stay.
