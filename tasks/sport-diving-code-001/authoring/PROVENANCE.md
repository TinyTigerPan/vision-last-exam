# Provenance & Verification Notes: `sport-diving-code-001`

## Sources & License

All 10 clips are excerpted from two native `1920x1080 @ 50 fps` European Aquatics Championships Paris 2026 live broadcast finals (August 5–6, 2026; `source_license = "YouTube-Standard-Academic-Research"`, `face_policy = "public_broadcast_exception"`). Every clip uses the exact same horizontal crop (`1568x1080`, `x=0..1568`) to eliminate the top-right `EUROVISION SPORT` bug while preserving full vertical headroom, has `0` audio streams (`-an`), and is stripped of container/stream metadata (`-map_metadata -1 -fflags +bitexact`).

| Clip | Official GT | Apparatus | Diver (Paris 2026) | Source Video | Clean Window (s) | OMEGA Pre-Dive GT Graphic (Source) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `clip_01.mp4` | `5156B` | 3 m | Moritz Wesemann (GER, R6) | `https://www.youtube.com/watch?v=67bSH4uVP_Y` | `4716.40–4720.30` | `4693.5 s`: `DIVE 5156B` (Forward 2.5 Som 3 Twists, DD 3.9) |
| `clip_02.mp4` | `5253B` | 10 m | Romano Wang (ITA, R1) | `https://www.youtube.com/watch?v=oT9GJHPnmMw` | `401.50–405.20` | `385.5 s`: `DIVE 5253B` (Back 2.5 Som 1.5 Twists, DD 3.2) |
| `clip_03.mp4` | `5255B` | 10 m | Oleksii Sereda (UKR, R6) | `https://www.youtube.com/watch?v=oT9GJHPnmMw` | `4961.80–4965.65` | `4946.0 s`: `DIVE 5255B` (Back 2.5 Som 2.5 Twists, DD 3.6) |
| `clip_04.mp4` | `5154B` | 3 m | Matteo Santoro (ITA, R1) | `https://www.youtube.com/watch?v=67bSH4uVP_Y` | `510.40–514.30` | `500.0 s`: `DIVE 5154B` (Forward 2.5 Som 2 Twists, DD 3.4) |
| `clip_05.mp4` | `407C` | 3 m | Giovanni Tocci (ITA, R6) | `https://www.youtube.com/watch?v=67bSH4uVP_Y` | `4372.20–4376.00` | `4343.5 s`: `DIVE 407C` (Inward 3.5 Som Tuck, DD 3.4) |
| `clip_06.mp4` | `6243D` | 10 m | Ole Johannes Rosler (GER, R3) | `https://www.youtube.com/watch?v=oT9GJHPnmMw` | `2692.10–2695.95` | `2673.5 s`: `DIVE 6243D` (Armstand Back 2 Som 1.5 Twists, DD 3.2) |
| `clip_07.mp4` | `109C` | 3 m | Jules Bouyer (FRA, R6) | `https://www.youtube.com/watch?v=67bSH4uVP_Y` | `4088.50–4092.40` | `4075.5 s`: `DIVE 109C` (Forward 4.5 Som Tuck, DD 3.8) |
| `clip_08.mp4` | `5337D` | 3 m | Nikita Shleikher (NAB, R6) | `https://www.youtube.com/watch?v=67bSH4uVP_Y` | `4430.80–4434.60` | `4415.5 s`: `DIVE 5337D` (Reverse 1.5 Som 3.5 Twists, DD 3.5) |
| `clip_09.mp4` | `6245D` | 10 m | Mark Hrytsenko (UKR, R5) | `https://www.youtube.com/watch?v=oT9GJHPnmMw` | `3969.10–3972.95` | `3954.0 s`: `DIVE 6245D` (Armstand Back 2 Som 2.5 Twists, DD 3.6) |
| `clip_10.mp4` | `207B` | 10 m | Ruslan Ternovoi (NAB, R5) | `https://www.youtube.com/watch?v=oT9GJHPnmMw` | `4161.00–4164.80` | `4146.0 s`: `DIVE 207B` (Back 3.5 Som Pike, DD 3.6) |

## Anti-Shortcut Design & Visual Proof

- Ten distinct European finalists from August 2026 broadcasts (zero pretraining memorization, zero diver repetition).
- Includes three minimal twisting pairs on identical apparatus (`5154B` vs `5156B`, `5253B` vs `5255B`, `6243D` vs `6245D`) plus non-twisting extreme somersaults (`109C`, `207B`, `407C`) and Group 5 Free-position boundary (`5337D`).
- Tight uniform clip duration band (`3.70–3.90 s`), single uncut 50 fps live shots strictly before underwater cuts or slow-mo replays, random-guess chance `~1.65e-18`.
- Visual verification contact sheet of takeoff, mid-flight, and entry frames is provided in `authoring/key_frames_sheet.jpg`.
