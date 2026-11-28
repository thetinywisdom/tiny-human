# Pebble pickup: animation handoff

Tiny You (the cloud) picks up a pebble: it turns its back, squats, takes the pebble, turns round holding it up, then lifts it onto its head. This is the sequence the prototype plays in onboarding Beat 2, exported frame for frame.

**18 frames · 6.0 s total · cell 51 × 34 px · transparent PNG**

## Files

| File | What it is |
|---|---|
| `pebble-pickup_preview.gif` | The whole sequence at real timing, on grass, with the ground pebble |
| `pebble-pickup_contact-sheet.png` | All frames, labelled, with durations (8×) |
| `pebble-pickup_sheet.png` | Sprite sheet at native size, one row, character only |
| `pebble-pickup_sheet@8x.png` | Same, enlarged 8× (nearest-neighbour) |
| `pebble-pickup_sheet_with-ground-pebble@8x.png` | Same, with the pebble on the ground where the game puts it |
| `frames/`, `frames@8x/` | Every frame as its own PNG |
| `timeline.json` | Frame order, durations, sheet offsets, anchor, palette, notes |

**Anchor:** pixel (24.5, 31) in every cell, between the feet on the ground line. Keep it fixed when redrawing, so frames line up in the game.

**Palette:** body light `#e6f3ff`, body `#c4e2fb`, body shade `#94c6f2`, face `#2b5e9a`, outline and limbs `#6aa8e6`, pebble `#a29b92`, pebble shade `#6f6962`.

## The frames

| # | Frame | ms | Source |
|---|---|---|---|
| 01 | Standing over the pebble, facing you | 300 | Original sheet (turn) |
| 02–04 | Turning away: 3/4, side, 3/4 back | 65 each | Original sheet (turn) |
| 05 | Back to you, looking at the pebble | 450 | Original sheet (turn) |
| 06 | Squat | 195 | **Derived** |
| 07 | Deep squat, arms forward | 300 | **Derived** |
| 08 | Grab: the pebble leaves the ground here | 450 | **Derived** |
| 09 | Rise, holding it in front | 360 | **Derived** |
| 10 | Standing, still facing away | 445 | **Derived** |
| 11–13 | Turning back to you | 65 each | Original sheet (turn) |
| 14–15 | Facing you, pebble held up on the right hand (loops while it talks) | 600 each | **Derived** |
| 16 | Lifting the pebble onto its head | 740 | **Derived** |
| 17–18 | Idle with the pebble riding on its head | 600 each | Original idle + pebble |

"Derived" frames were built by moving and recombining pixels from the original Cloud Crew sheet, with only a few new pixels (shins, fist, arm lines). They're stand-ins for proper drawings.

## What needs real illustration

1. **The back-view squat and grab (06–10) is the weakest part.** The arms only slide sideways toward the body, and the body just drops. A real version should show the arms reaching forward and down past the body, the body leaning forward, and the knees bending.
2. **The pebble disappears during the turn back (11–13).** The turn frames come from the sheet and don't show anything in hand. Each needs the pebble in the hand that's raising it.
3. **No "looking down" from behind (05).** It's the plain back pose. A slight forward tilt of the top of the cloud would sell it.
4. **The pebble is two different sizes.** On the ground it's drawn at the world's coarser pixel size (8 × 6 px in this cell). In the hand and on the head it's 4 × 3 px. They should be one size; we suggest the smaller one, matching the cloud's pixel density.
5. **Lifting onto the head (16) jumps straight from the hand to the head.** One in-between frame with the hand halfway up would smooth it.

Nice to have: anticipation before the squat (a 1 px rise), and a small settle (1 px dip) when it stands back up.
