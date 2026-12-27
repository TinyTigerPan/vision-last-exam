# Provenance & Verification Notes: `sport-soccer-var-offside-001`

## Sources & License

All 10 clips are excerpted from 7 public YouTube Serie A wide-angle broadcast recordings (`source_license = "YouTube-Standard-Academic-Research"`, `face_policy = "public_broadcast_exception"`). Every clip uses the exact same uniform crop (`1920x672`, `y=160..832`) to remove broadcast scoreboards, clocks, team badges, watermarks, and tickers without artificial black mask boxes, is re-encoded to uniform `50 fps` H.264 `yuv420p` with `0` audio streams (`-an`), and has all metadata stripped (`-map_metadata -1 -fflags +bitexact`).

| Clip | Label | Match & Incident | Source Video | Clean Window (Dur) | Kick Frame (Rel) | Objective VAR / SAOT Reveal (Source) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `clip_01.mp4` | `offside` | Udinese vs Napoli (2025/26 R15, 51' Davis) | `https://www.youtube.com/watch?v=feFdF9bP5p4` | `16.65–18.55s` (`1.88s`) | `0.55s` (`f=28`) | `39.0–42.0s` SAOT 3D graphic (6-pt FIFA homography: Davis `10.85 m` vs Napoli CB `10.88–11.15 m`, foreground #31 `11.89 m`) |
| `clip_02.mp4` | `onside` | Atalanta vs Napoli (2026/27 R16, Dec 20 2026, 45+1' McTominay) | `https://www.youtube.com/watch?v=fWtrUVVkeVQ` | `390.80–392.65s` (`1.86s`) | `0.65s` (`f=32`) | `400.0–404.0s` on-field offside flag overturned to `onside` by VAR/SAOT |
| `clip_03.mp4` | `onside` | Atalanta vs Napoli (2026/27 R16, Dec 20 2026, 65' Krstovic) | `https://www.youtube.com/watch?v=fWtrUVVkeVQ` | `407.65–409.55s` (`1.90s`) | `1.77s` (`f=88`) | `420.0–424.0s` on-field offside flag overturned to `onside` by VAR/SAOT (attacker in own half on halfway line) |
| `clip_04.mp4` | `offside` | Torino vs Napoli (2025/26 R7, 90+3' Lang) | `https://www.youtube.com/watch?v=X-zI11sEsg8` | `102.80–105.20s` (`2.40s`) | `0.56s` (`f=28`) | `119.5–120.5s` SAOT 3D graphic (#70 offside on 6-yard line at #21's shot despite 180 px 2D x-inversion) |
| `clip_05.mp4` | `offside` | Genoa vs Udinese (2024/25 R31, 90+3' Bravo) | `https://www.youtube.com/watch?v=zrI6mHZOi9Q` | `89.30–91.70s` (`2.40s`) | `0.78s` (`f=39`) | `102.0s` SAOT 3D graphic (attacker offside vs Genoa #55 along mowed grass stripe; foreground #3 projects behind #55) |
| `clip_06.mp4` | `onside` | AC Milan vs Como (2026/27 R16, Dec 20 2026, Nico Paz) | `https://www.youtube.com/watch?v=fWtrUVVkeVQ` | `232.10–234.50s` (`2.40s`) | `1.20s` (`f=60`) | `235.5–239.0s` valid goal confirmed by mandatory Serie A SAOT check |
| `clip_07.mp4` | `offside` | Lecce vs AC Milan (2025/26 R2, 60' Gimenez) | `https://www.youtube.com/watch?v=f_vXS07KihI` | `55.60–58.20s` (`2.60s`) | `1.40s` (`f=70`) | `69.0s` SAOT 3D graphic & `72.0s` VAR offside signal (2D x-inverted along oblique 18-yard line) |
| `clip_08.mp4` | `onside` | Lecce vs AC Milan (2025/26 R2, 66' Loftus-Cheek) | `https://www.youtube.com/watch?v=f_vXS07KihI` | `75.00–77.60s` (`2.60s`) | `1.18s` (`f=59`) | `78.5–84.0s` valid goal confirmed by mandatory Serie A SAOT check (same match/camera as `clip_07`) |
| `clip_09.mp4` | `onside` | Como vs Lazio (2025/26 R1, 47' Douvikas) | `https://www.youtube.com/watch?v=LKHpwK9TRxc` | `26.40–28.80s` (`2.40s`) | `0.80s` (`f=40`) | `31.5–36.0s` valid goal confirmed by mandatory Serie A SAOT check along mowed grass stripes |
| `clip_10.mp4` | `offside` | Inter vs Udinese (2025/26 R2, 56' Dimarco/Thuram) | `https://www.youtube.com/watch?v=_qkp-Gbahm4` | `115.80–117.65s` (`1.86s`) | `0.75s` (`f=38`) | `129.0–133.2s` SAOT 3D graphic (Thuram offside along oblique 18-yard line despite 30 px 2D x-inversion) |

## Anti-Shortcut Balance & Visual Proof

- Every clip is trimmed strictly before ball-in-net outcomes, goal celebrations, defender offside appeals, assistant flags, replay cuts, or VAR graphics.
- Pair-matched duration distributions: `onside` mean `2.232 s` (`[1.86, 1.90, 2.40, 2.40, 2.60]`) vs. `offside` mean `2.228 s` (`[1.86, 1.88, 2.40, 2.40, 2.60]`).
- Both source channels (`@seriea` and `Football House`) appear in both classes, and `Lecce vs AC Milan` (`f_vXS07KihI`) appears once as `offside` (`clip_07`) and once as `onside` (`clip_08`).
- Three clips (`clip_02, 03, 06`) are from December 20, 2026 regular-season fixtures, eliminating pretraining memorization risk.
- Label order is shuffled non-periodically (`['offside', 'onside', 'onside', 'offside', 'offside', 'onside', 'offside', 'onside', 'onside', 'offside']`); random-guess pass chance is `(1/2)^10 = 0.098%`.
- Reviewer contact sheets: `authoring/kick_frames_sheet.jpg` (exact kick-contact frames for all 10 clips) and `authoring/clip_01_homography_proof.jpg` (6-point FIFA pitch homography calibration proof for `clip_01`).
