# Provenance & Verification Notes: `sport-skateboard-trick-001`

## Sources & License

All 10 clips are excerpted from 3 native `3840x2160 @ 59.94 fps` Skate IQ *Break 100* flatground YouTube videos (`source_license = "YouTube-Standard-Academic-Research"`), cropped strictly waist-down (`strict_zero_face`) to uniform `1280x720 @ 59.94 fps`, `108` frames (`1.802 s`), `0` audio streams (`-an`), and stripped of metadata (`-map_metadata -1 -fflags +bitexact`).

| Clip | GT Label | Skater & Source Video | Raw Window (s) | Active Footing & View | Official Break 100 GT & Slow-Mo Verification |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `clip_01.mp4` | `hardflip` | Micky Papa (`https://www.youtube.com/watch?v=7bPASLJ9jco`) | `626.62–628.42` | Regular (`Switch Hardflip`), R->L, Back | `SCORE 70->71 \| Switch Hardflip` + slow-mo B-cam at `10:28.6–10:31.2` |
| `clip_02.mp4` | `inward_heelflip` | Micky Papa (`https://www.youtube.com/watch?v=7bPASLJ9jco`) | `670.05–671.85` | Goofy (`Inward Heel`), L->R, Back | `SCORE 77->78 \| Inward Heel` + slow-mo B-cam at `11:13.0–11:16.0` |
| `clip_03.mp4` | `inward_heelflip` | Jeff DeChesare (`https://www.youtube.com/watch?v=7AyCEMc7nDU`) | `200.30–202.10` | Regular (`Inward Heelflip`), R->L, Back | `SCORE 16->17 \| Inward Heelflip` |
| `clip_04.mp4` | `varial_kickflip` | Jeff DeChesare (`https://www.youtube.com/watch?v=7AyCEMc7nDU`) | `123.85–125.65` | Goofy (`Switch Varial Flip`), L->R, Back | `SCORE 9->10 \| Switch Varial Flip` + slow-mo B-cam at `02:06.0–02:08.5` |
| `clip_05.mp4` | `varial_kickflip` | Micky Papa (`https://www.youtube.com/watch?v=7bPASLJ9jco`) | `1092.05–1093.85` | Regular (`Switch Varial Flip`), L->R, Front | `SCORE 108->109 \| Switch Varial Flip` |
| `clip_06.mp4` | `360_flip` | Micky Papa (`https://www.youtube.com/watch?v=7bPASLJ9jco`) | `155.55–157.35` | Regular (`Switch Tre Flip`), R->L, Back | `SCORE 31->32 \| Switch Tre Flip` |
| `clip_07.mp4` | `kickflip` | Mitchie Brusco (`https://www.youtube.com/watch?v=FINdp77sens`) | `262.10–263.90` | Goofy (`Kickflip`), R->L, Front | `SCORE 28->29 \| Kickflip` |
| `clip_08.mp4` | `hardflip` | Mitchie Brusco (`https://www.youtube.com/watch?v=FINdp77sens`) | `1674.75–1676.55` | Goofy (`Hardflip`), R->L, Front | `SCORE 72->73 \| Hardflip` |
| `clip_09.mp4` | `360_flip` | Mitchie Brusco (`https://www.youtube.com/watch?v=FINdp77sens`) | `797.05–798.85` | Goofy (`Tre Flip`), R->L, Front | `SCORE 48->49 \| Tre Flip` + slow-mo B-cam at `13:21.5–13:25.0` |
| `clip_10.mp4` | `heelflip` | Jeff DeChesare (`https://www.youtube.com/watch?v=7AyCEMc7nDU`) | `94.55–96.35` | Regular (`Heelflip`), R->L, Back | `SCORE 4->5 \| Heelflip` |

## Anti-Shortcut Balance & Visual Proof

- No skater repeats any trick class; every coupled class (`varial_kickflip`, `hardflip`, `inward_heelflip`, `360_flip`) includes 2 distinct skaters and exact `1 regular + 1 goofy` active footing (`5 regular / 5 goofy` overall).
- Identical `1280x720`, `59.94 fps`, `108` frames (`1.802 s`), `0` intra-clip cuts across all 10 clips; random-guess chance `(1/6)^10 = 1.65e-8`.
- Visual verification contact sheet of pop, mid-air rotation, and catch frames is provided in `authoring/key_frames_sheet.jpg`.
