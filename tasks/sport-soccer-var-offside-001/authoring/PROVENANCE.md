# Provenance: `sport-soccer-var-offside-001`

16 uncut clips (8 on, 8 off; 17.27 MiB; 6 YT + 6 DM; `public_broadcast_exception`). Uniform `1920x672` (no scoreboards), `25fps` H.264 `yuv420p` (`0%` dups), `0` audio, stripped metadata. Balanced `6v6` Serie A (`1080p`) + `2v2` Super Lig (`720p->672p`), 9/16 post-Apr 2026, matched durations (`[1.88,1.92,2.40x4,2.60x2]`, chance `0.0015%`). 0-indexed kick frames verified via 4x boot zoom:

| # | Y | Match | Src | s | f | Proof |
| :- | :- | :- | :- | :- | :- | :- |
| 01 | off | BJK-GS 26/27 5' | `xc1glyi` | 2.4 | 5 | Flag 309s; H +0.91m |
| 02 | on | ATA-NAP 26/27 45+' | `fWtrUVVkeVQ` | 1.88 | 17 | Overturned VAR 400s |
| 03 | on | ATA-NAP 26/27 65' | `fWtrUVVkeVQ` | 1.92 | 42 | Overturned 420s; own half |
| 04 | off | TOR-NAP 25/26 93' | `X-zI11sEsg8` | 2.4 | 13 | SAOT 120s (rebound) |
| 05 | off | GEN-UDI 24/25 93' | `zrI6mHZOi9Q` | 2.4 | 18 | SAOT 102s (stripes) |
| 06 | on | BOL-INT 26/27 69' | `u1kmQ5SxtJQ` | 2.4 | 35 | SAOT ONSIDE 90.4s (ball) |
| 07 | off | LEC-MIL 25/26 60' | `f_vXS07KihI` | 2.6 | 35 | SAOT 69s/VAR 72s (pr 08) |
| 08 | on | LEC-MIL 25/26 66' | `f_vXS07KihI` | 2.6 | 28 | Valid SAOT 78.5s (pr 07) |
| 09 | on | COM-LAZ 25/26 47' | `LKHpwK9TRxc` | 2.4 | 21 | Valid SAOT 31.5s |
| 10 | off | MIL-JUV 25/26 36' | `xa753bo` | 1.92 | 31 | VAR NO GOAL 2474s; 0.97m |
| 11 | off | BJK-SAM 26/27 36' | `xc33hyq` | 2.6 | 14 | SAOT OFSAYT 79cm (pr 12) |
| 12 | on | BJK-SAM 26/27 73' | `xc33hyq` | 2.6 | 12 | Valid SAOT 1.32m (pr 11) |
| 13 | off | MIL-INT 24/25 7' | `x9dfhyq` | 1.88 | 5 | VAR 698s (2-pass trap) |
| 14 | on | KON-BJK 26/27 42' | `xbzadda` | 2.4 | 8 | Valid SAOT (no box) |
| 15 | off | MIL-INT 24/25 33' | `x9dfhyq` | 2.4 | 27 | Offside 2252s; H 1.28m |
| 16 | on | NAP-MIL 26/27 52' | `xc552yy` | 2.4 | 13 | Valid SAOT (decoy #19) |

Proofs: `kick_frames_sheet.jpg`, `clip_{01,10,15}_homography_proof.jpg`.
