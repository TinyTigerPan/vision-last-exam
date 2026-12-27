# Provenance, Solvability & Anti-Shortcut Notes (`phys-tuningfork-splash-001`)

## 1. Ground Truth Provenance

- **Source page:** https://commons.wikimedia.org/wiki/File:Tuning_fork_creates_splashes_in_water.webm
- **Author:** Lordgurke
- **Source license:** CC BY-SA 4.0
- **Capture parameters:** Stationary-camera slow-motion recording captured at 480 fps and played back at 30 fps (1/16 real time, `1280x720`, `26.10 s`, 783 frames).
- **Downloaded source SHA-256:** `6a1d4aa558f3c70cc13a06df383b93bea13921ed3116f7b8811f08a336e996c2`
- **Objective Ground Truth:** Ground truth is the exact source-video frame order of the eight non-overlapping clips extracted deterministically from the unedited continuous Wikimedia recording (`ascending_order = [6, 2, 5, 8, 7, 3, 1, 4]`), with zero subjective annotation or LLM labeling.

## 2. Media Construction & Anti-Shortcut Sanitization

- **Spatial crop (`640x540`, lossless 1:1 from `x=0..640, y=0..540`):** Removes the right-side tuning-fork handle/tine shaft so rigid hand/fork motion cannot be used as a shortcut.
- **Bowl-interior occlusion:** An opaque black elliptical mask (`center=(545, 487)`, `axes=(410, 228)`) covers the interior water surface while keeping the outer glass rim and entire dark airborne flight arena unobstructed (preventing slow water-reflection pixel-correlation matching across gaps).
- **Non-overlapping temporal windowing (zero shared frames):** Eight equal-length `8`-frame (`0.267 s`) clips separated by non-uniform unshown temporal gaps of `4–7` frames (`0.133–0.233 s`), separated in `input.mp4` by `3` all-black frames (`0.100 s`), total `85` frames (`2.833 s`), `0` audio streams, metadata stripped.
- **VP9 codec-drift sanitization:** Inspection of the source VP9 recording revealed subtle (< 1 gray-level) inter-frame GOP quantization drift even on completely empty static wall patches. Each clip therefore receives an independent deterministic mild photometric gain/bias normalization (`gain in [0.96, 1.04]`, `bias in [-3.0, +3.0]`) and subtle independent Gaussian readout dither (`sigma = 2.0/255`) before H.264 `yuv420p` (`crf=16`) encoding.
- **Transformed `input.mp4` SHA-256:** `860f32017efbc1bb25a55826a08c7da09282474db3ae8ad079e29b728e9a4c1d` (`487,786` bytes).

| Chronological Rank | Input Clip ID | Source Frames (30 fps) | Source Time (s) | Unshown Gap to Next Clip |
| :--- | :---: | :---: | :---: | :---: |
| T1 | `6` | `242–249` | `8.067–8.300` | `5` frames (`0.167 s`) |
| T2 | `2` | `255–262` | `8.500–8.733` | `4` frames (`0.133 s`) |
| T3 | `5` | `267–274` | `8.900–9.133` | `5` frames (`0.167 s`) |
| T4 | `8` | `280–287` | `9.333–9.567` | `7` frames (`0.233 s`) |
| T5 | `7` | `295–302` | `9.833–10.067` | `5` frames (`0.167 s`) |
| T6 | `3` | `308–315` | `10.267–10.500` | `4` frames (`0.133 s`) |
| T7 | `1` | `320–327` | `10.667–10.900` | `4` frames (`0.133 s`) |
| T8 | `4` | `332–339` | `11.067–11.300` | — (end) |

## 3. Solvability Reason (TASK_DESIGN.md §3.2)

In the unmasked airborne region above and to the left of the elliptical bowl occluder (`640x540`, 30 fps playback of 480 fps capture), high-contrast ejected water droplets travel along free-fall ballistic parabolas obeying a shared downward gravitational acceleration $g_y \approx +0.52\text{ px/frame}^2$ (consistent with $g = 9.81\text{ m/s}^2$ at 480 fps and the ~7 cm dish scale). By detecting bright airborne droplets relative to the static backdrop inside each 8-frame clip, fitting each tracklet's 2D kinematics $(x(t), y(t)) = (x_0 + v_x t,\, y_0 + v_y t + \frac{1}{2}g_y t^2)$, and jointly fitting cross-gap parabolas for integer inter-clip gaps $\Delta t > 0$, five persistent multi-clip ballistic arcs (`D1` bridging `6→2→5`, `D2` bridging `2→5→8→7`, twin arc `S05/D3b` bridging `7→3→1`, and right-side droplet `D4` bridging `3→1→4`) chain all seven consecutive transitions directly (see `authoring/solvability_evidence.jpg`). Every true consecutive transition achieves the #1 global ballistic-continuity residual (`0.48–5.50 px` RMS vs. `≥ 5.76–15.43 px` for competing transitions on 6/7 links, and a global minimum-RMS Hamiltonian path of `19.71 px` vs. `33.45 px` for the runner-up), while downward gravitational curvature $+g_y > 0$ breaks time-reversal symmetry, uniquely recovering `[6, 2, 5, 8, 7, 3, 1, 4]` well beyond centroid localization error (~1–2 px).

### Ideal-Observer Ballistic Continuity Verification (on decoded `input.mp4`)

| Transition | Bridging Droplet Arc(s) | Recovered Gap (True Gap) | Best Ballistic RMS (px) | Runner-Up Candidate RMS (px) |
| :--- | :--- | :---: | :---: | :---: |
| `Clip 6 → Clip 2` (T1→T2) | `D1` | `5` (`5`) | `3.22` | `7.40` (Clip 3) |
| `Clip 2 → Clip 5` (T2→T3) | `D1`, `D2` | `4` (`4`) | `2.06` | `8.30` (Clip 1) |
| `Clip 5 → Clip 8` (T3→T4) | `D2` | `5` (`5`) | `3.36` | `15.43` (Clip 7) |
| `Clip 8 → Clip 7` (T4→T5) | `D2` (left flank fall) | `6` (`7`) | `5.50` | `8.65` (Clip 4) |
| `Clip 7 → Clip 3` (T5→T6) | `S05` (twin launch) | `5` (`5`) | `2.22` | `2.51` (Clip 2, excluded globally) |
| `Clip 3 → Clip 1` (T6→T7) | `S05`, `D3b`, `D4` | `5` (`4`) | `0.48` | `5.76` (Clip 4) |
| `Clip 1 → Clip 4` (T7→T8) | `D4` (right-side fall) | `5` (`4`) | `2.86` | `13.24` (Clip 8) |

## 4. Classical CV Anti-Shortcut Verification (on decoded `input.mp4`)

All ten classical frame-similarity, optical-flow, background, spectral, and motion-energy baselines fail completely (0% exact match, 0% cyclic shift):

- Boundary `MAE-TSP`: `0/7` adjacent transitions (`tau = 0.571`)
- Doubly-centered `DC-MAE-TSP`: `0/7` adjacent transitions (`tau = 0.536`)
- Z-normalized `ZM-MAE-TSP`: `2/7` adjacent transitions (`tau = 0.571`)
- Doubly-centered `ZM-DC-TSP`: `4/7` adjacent transitions (`tau = 0.357`)
- Normalized cross-correlation `NCC-TSP`: `3/7` adjacent transitions (`tau = 0.607`)
- Background-subtracted cosine `BG-COS-TSP`: `0/7` adjacent transitions (`tau = 0.643`)
- Farneback optical-flow forward warp `FLOW-TSP`: `0/7` adjacent transitions (`tau = 0.571`)
- Empty-wall background patch `WALL-MAE-TSP`: `0/7` adjacent transitions (`tau = 0.571`)
- Spectral Fiedler ordering: `1/7` adjacent transitions (`tau = 0.607`)
- Motion-energy sort: `1/7` adjacent transitions (`tau = 0.321`)
