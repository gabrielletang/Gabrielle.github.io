# Play log: water-sort_b_trial2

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

1. Started browser, opened URL -> title overlay "WATER SORT" with clear rules (tap a tube, then another; same colour or empty tube; every deal verified solvable), START button, Mute/Home/English buttons.
2. Clicked START -> Level 1: 5 tubes (3 mixed with yellow/blue/red, 2 empty), counters LEVEL 1 / MOVES 0 / BEST —, UNDO and RESTART greyed out.
3. Clicked tube 1 -> tube lifts with yellow glow and a small arrow above it; very clear selection.
4. Clicked empty tube 4 -> yellow poured, MOVES 1, UNDO/RESTART become active.
5. Selected tube 1 (blue top) and clicked tube 3 (yellow top) as a deliberate invalid move -> nothing poured, move count unchanged, tube 1 stayed selected; no visible error message or shake captured.
6. Clicked empty tube 5 -> both blue units poured together, MOVES 2.
7. Tube 2 blue -> tube 5 -> tube 5 full of blue, gets a green outline to mark completion, MOVES 3.
8. Clicked UNDO -> blue returned to tube 2, MOVES back to 2. Undo works correctly.
9. Redid tube 2 -> tube 5 (MOVES 3); tube 3 yellow -> tube 4 (MOVES 4).
10. Tube 2 yellow -> tube 4 (yellow complete, green outline); tube 1 red -> tube 3 (MOVES 6).
11. Tube 2 red -> tube 3 -> "CLEARED!" overlay, 3 stars, "Level 1 cleared in 7 moves", NEW RECORD badge, Best: 7, NEXT LEVEL / SHARE SCORE buttons.
12. Clicked NEXT LEVEL -> unexpectedly returned to the title overlay, which said "No record yet — clear a level!" despite the record just set (inconsistent).
13. Clicked START -> Level 2: 6 tubes (4 mixed with green/blue/red/yellow, 2 empty), BEST shows — again.
14. Moves 1-4: tube1 green -> 5, tube2 green -> 5, tube1 blue -> 6, tube2 blue -> 6. All worked as expected.
15. Moves 5-9: tube1 red -> tube2, tube1 green -> 5, tube3 red -> 2, tube3 blue -> 6, tube4 blue -> 6 (blue complete).
16. Moves 10-13: tube4 red -> empty tube1, tube2 red x3 -> tube1 (red complete), tube3 yellow -> 2, tube3 green -> 5 (green complete).
17. Move 14: tube4 yellow x2 -> tube2 -> "CLEARED!" 2 stars, 14 moves, NEW RECORD, Best: 14.
18. Quit browser.

Notes: controls are intuitive and responsive; selection highlight and completed-tube outline are good feedback; invalid moves fail silently (no message); NEXT LEVEL routing through the title screen with "No record yet" text felt like a small bug; levels 1-2 are very easy; no sound observed (headless).

## (c) Final answer

I played Water Sort version B, clearing Level 1 (7 moves, 3 stars) and Level 2 (14 moves, 2 stars), testing an invalid pour and the Undo button along the way. Controls were clear and reliable; the main issues were silent rejection of invalid pours and a "Next Level" flow that bounced back to the title screen claiming "No record yet" after a record had just been set. The early levels were very easy.

PLAY SUMMARY: I started the game, cleared Level 1 in 7 moves (3 stars) and Level 2 in 14 moves (2 stars), for 21 pours in total. Along the way I tried a deliberately invalid pour (rejected silently) and used Undo once, which correctly reverted the move and the move counter.
ENGAGEMENT: 6 | The sorting is satisfying and the completion outlines and star ratings feel rewarding, but the first two levels were too easy to be challenging.
FUNCTIONALITY: 7 | Tap-to-select-then-pour, multi-unit pours, Undo and win detection all worked reliably, but invalid moves give no clear feedback and "Next Level" oddly returned to the title screen showing "No record yet" right after a new record.
CONTINUE PLAYING: 6 | I'd play a few more levels to see if difficulty ramps up, but the easy start and slightly clunky level transition reduce the pull.
