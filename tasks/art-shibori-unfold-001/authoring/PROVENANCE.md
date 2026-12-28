# Provenance & Curation Audit — `art-shibori-unfold-001`

- **Task ID**: `art-shibori-unfold-001`
- **Domain / Capability**: D10 Arts & Media / II. Hyper-Capacity
- **Single Source Creator**: `Handmade あちょ` (YouTube Channel `UChmOClQqqpiql9MeW0HFJgA`)
- **Substrate & Dye Standardization**: All 10 clips use identical standard rectangular white cotton Japanese *tenugui* cloths and pure natural indigo (*ai-zome*), eliminating substrate-shape, creator-style, and color-palette shortcuts.
- **Total Workspace Media Size**: `17.28 MiB` (10 silent H.264 MP4s at uniform `960x330`, `12 fps`, `-an`, `-map_metadata -1 -fflags +bitexact` + 10 stripped-EXIF pure-fabric JPEGs at uniform `450x750`).

## Minimal-Pair & Confusion Architecture

The 10 clips are organized into 4 minimal families plus 1 rotating-fold geometric cousin, interleaved in both clip order and deranged swatch order (zero fixed points):

1. **Square Accordion Pair (`clip_07` vs `clip_04`)**:
   - `clip_07` (`swatch_F`): Flat base edge dip -> two parallel vertical beaded indigo columns.
   - `clip_04` (`swatch_B`): Rotated 45°, single vertex dipped ~2/3 depth -> interlocking diamonds with white diamond voids.
2. **Isosceles Right Triangle (45-45-90) Pair (`clip_01` vs `clip_09`)**:
   - `clip_01` (`swatch_G`): Flat base edge dip -> dense 8-fold diamond star lattice.
   - `clip_09` (`swatch_E`): Two-vertex dip (deep 90° + shallow 45°) -> isolated large 4-lobe medallions + small 4-point starlets on white.
3. **Equilateral Triangle (60-60-60) Minimal Trio (`clip_06` vs `clip_02` vs `clip_10`)**:
   - `clip_06` (`swatch_A`): All 3 vertices dipped (1 deep + 2 shallow) -> hexagonal lattice of isolated alternating big & small 6-petal snowflakes.
   - `clip_02` (`swatch_D`): Paintbrush along all 3 flat edges only -> thin-line equilateral triangular wireframe lattice.
   - `clip_10` (`swatch_H`): Single vertex dip + opposite base edge dip -> solid dark-indigo circles nested within triangular star-line lattice.
4. **Spiral Roll Cylinder Pair (`clip_03` vs `clip_08`)**:
   - `clip_03` (`swatch_I`): Clamped circular faces, horizontal immersion -> horizontal indigo bands with progressively varying white spacing.
   - `clip_08` (`swatch_C`): Unclamped vertical dual-end dip -> full-length vertical indigo stripes split by a sharp central white stripe (also confusable with `clip_07`).
5. **Rotating Asanoha Cousin (`clip_05`)**:
   - `clip_05` (`swatch_J`): Full rotating *asanoha* (hemp-leaf) triangle fold + flat base edge dip -> bold hemp-leaf pinwheel tessellation (visually confusable with `clip_01`).

## Clip-by-Clip Source Table

| Clip | True Swatch | Source URL | Raw Assembly Segments `(t0, t1, speed)` | Output Dur | Video Crop (`640x360` src) | Reveal Frame `t` | Swatch Norm Crop `(rot°, x0, y0, x1, y1)` |
|---|---|---|---|---:|---|---:|---|
| `clip_01` | `swatch_G` | https://www.youtube.com/watch?v=Vb2HtEFTx-0 | `(20.0, 236.0, 18x)`, `(236.0, 344.0, 9x)` | 24.00s | `640x220+0+0` | 535.0s | `(-2.2°, 0.340, 0.030, 0.615, 0.960)` |
| `clip_02` | `swatch_D` | https://www.youtube.com/watch?v=OnAmJdhJ2mM | `(0.0, 0.30, 0.25x)`, `(12.0, 99.0, 5x)` | 18.58s | `640x220+0+0` | 214.0s | `(-2.5°, 0.405, 0.030, 0.740, 0.970)` |
| `clip_03` | `swatch_I` | https://www.youtube.com/watch?v=dbhm8hopPYw | `(12.0, 117.5, 5.5x)` | 19.17s | `640x220+0+0` | 220.0s | `(-1.0°, 0.320, 0.030, 0.665, 0.970)` |
| `clip_04` | `swatch_B` | https://www.youtube.com/watch?v=--ggH2vuHRo | `(0.0, 0.60, 0.4x)`, `(39.5, 123.5, 4.5x)` | 20.17s | `seg0:+0+90`, `seg1:+0+0` | 355.0s | `(0.0°, 0.382, 0.115, 0.578, 0.755)` |
| `clip_05` | `swatch_J` | https://www.youtube.com/watch?v=fR2BHvDBO34 | `(21.0, 152.0, 11x)`, `(152.0, 240.0, 8x)` | 22.92s | `640x220+0+0` | 430.0s | `(-1.0°, 0.442, 0.185, 0.648, 0.960)` |
| `clip_06` | `swatch_A` | https://www.youtube.com/watch?v=pbEkzWOYNg4 | `(286.0, 520.0, 11x)` | 21.25s | `640x220+0+0` | 795.0s | `(-2.2°, 0.325, 0.030, 0.595, 0.960)` |
| `clip_07` | `swatch_F` | https://www.youtube.com/watch?v=LgxiWM_Hb1Y | `(20.0, 432.0, 28x)`, `(432.0, 502.0, 8x)` | 23.50s | `640x220+0+0` | 705.0s | `(-1.5°, 0.348, 0.065, 0.652, 0.955)` |
| `clip_08` | `swatch_C` | https://www.youtube.com/watch?v=D6XWhkHt1Bo | `(5.0, 150.0, 7x)` | 20.75s | `640x220+0+0` | 220.0s | `(-0.5°, 0.325, 0.045, 0.635, 0.765)` |
| `clip_09` | `swatch_E` | https://www.youtube.com/watch?v=xUCKsyE-GME | `(13.5, 149.0, 6.5x)` | 20.83s | `640x220+0+0` | 244.0s | `(-1.5°, 0.355, 0.030, 0.640, 0.755)` |
| `clip_10` | `swatch_H` | https://www.youtube.com/watch?v=xyrHX08IjC0 | `(5.5, 85.5, 4x)` | 20.00s | `640x220+0+0` | 188.0s | `(-1.2°, 0.405, 0.030, 0.720, 0.765)` |

## Verification Summary

- **Zero subtitles / text**: Exhaustive 12-fps scan across all 2,534 encoded frames of `clip_01.mp4`–`clip_10.mp4` yielded `0` flagged subtitle/title frames; visually confirmed via `verification_sheet.jpg` and 8-frame-per-clip contact sheets.
- **Zero spoilers**: Every clip terminates strictly before unclamping, sink rinsing, or unfolding.
- **Zero faces**: Overhead tabletop hands-only framing across all 10 clips (`strict_zero_face`).
- **Zero swatch leaks**: Every swatch (`swatch_A.jpg`–`swatch_J.jpg`) visually inspected individually at full resolution (`450x750`); strictly interior indigo-and-white fabric with zero wall, hanger, clothespin, hand, or caption pixels.
- **Uniform source resolution**: All 10 clips and 10 swatches derive from the same `640x360` source tier to prevent resolution/sharpness domain-gap shortcuts.
