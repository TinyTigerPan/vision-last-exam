Each of the 10 silent videos (`/workspace/clip_01.mp4` through `/workspace/clip_10.mp4`) records a real micro-focus cone-beam X-ray computed tomography (micro-CT) shallow polar-cap peel beneath the **upper pedicel dome** of an intact walnut (*Juglans regia*, `~40 mm` tall x `~32 mm` wide, `0.1 mm` isotropic voxels, CWI FleX-ray Lab scanner). Brighter pixels denote denser botanical tissue (outer woody endocarp shell, internal woody septa, and folded cotyledon seed lobes); dark pixels denote internal air locules, inter-cotyledon cleavage channels, and sulcal clefts.

Every video is standardized to `448x384`, `6.0 fps`, `37` frames (`6.17 s`), displaying a centered `38.4 mm x 38.4 mm` axial view (`1:1` physical aspect ratio, `10 px/mm`) flanked by `32 px` dark margins. Each walnut is rigidly aligned upright (pedicel base at top, pointed apex at bottom) with a `45 deg` bi-cotyledon meridian horizontal. Red triangular markers (`▸` left, `◂` right) mark this exact horizontal meridional cut plane `y = 0` running **Left** to **Right**. From frame `0` to frame `36`, the axial plane peels smoothly downward through only a **`3.6 mm` shallow upper-cap slab** (`d = 5.2 mm` to `d = 8.8 mm` beneath the pedicel shell pole, `0.10 mm/frame`). Everything deeper than `8.8 mm`—including a **`6.0 mm` unobserved solid-walnut blind wall** (`d = 8.8–14.8 mm`, `60` hidden slices) and the deep lower interior—remains hidden.

The 18 candidate images (`/workspace/section_A.png` through `/workspace/section_R.png`) are standardized orthogonal meridional X-ray micro-CT cross-sections (`416x250`, 8-bit grayscale, contrast-normalized, `1:1` physical aspect ratio at `20 px/mm`, zero labels or outer shell boundaries) sliced vertically along `y = 0`. Each image crops strictly inside the **deep lower interior core** from depth `d = 14.8 mm` (top edge) to `d = 27.2 mm` (bottom edge) and spans the central `20.8 mm` (`x = +-10.4 mm`) in the exact same **Left-to-Right** orientation as the videos (all outer endocarp silhouettes and the `6.0 mm` blind wall are excluded). Exactly 10 of the 18 images are the true deep lower-interior cross-sections of `/workspace/clip_01.mp4` through `/workspace/clip_10.mp4`; the other 8 are unused real deep cross-sections from strictly disjoint *Juglans regia* walnuts in the same CT dataset (oblique diagonal clefts, vertical/forked central pillars, and broadly fused heart cores).

For each clip, integrate the 3D anatomy revealed during the `3.6 mm` shallow upper-cap peel—left-vs-right cotyledon dome fullness, 3D drift `(dx/dd, dy/dd)` of inter-cotyledon cleavage channels and air bays across `y = 0`, and curvature of the woody placental septum and secondary folds—to infer which hidden deep meridional cross-section (`section_A` through `section_R`) belongs to that walnut. Every clip maps to a distinct cross-section (strict injection; no reuse).

- Input videos: `/workspace/clip_01.mp4` through `/workspace/clip_10.mp4`
- Candidate deep cross-sections: `/workspace/section_A.png` through `/workspace/section_R.png`
- Output file: `/workspace/answer.json`

Write a single UTF-8 JSON object to `/workspace/answer.json` with this exact schema:

```json
{
  "matches": {
    "clip_01": "<section_A..section_R>",
    "clip_02": "<section_A..section_R>",
    "clip_03": "<section_A..section_R>",
    "clip_04": "<section_A..section_R>",
    "clip_05": "<section_A..section_R>",
    "clip_06": "<section_A..section_R>",
    "clip_07": "<section_A..section_R>",
    "clip_08": "<section_A..section_R>",
    "clip_09": "<section_A..section_R>",
    "clip_10": "<section_A..section_R>"
  }
}
```

Grading rules:
- The top-level JSON object must contain only `"matches"`, mapping exact keys `clip_01` through `clip_10` (no missing, extra, duplicate, or whitespace-padded keys) to canonical section IDs `section_A` through `section_R` (strings with no leading/trailing whitespace).
- Strict injection required: all 10 assigned section IDs must be distinct (reusing any ID earns `0`); 8 decoy sections stay unassigned.
- Non-standard JSON constants (`NaN`, `Infinity`, `-Infinity`) and malformed JSON are rejected.
- All-or-nothing binary grading: reward is `1` iff all 10 matches equal ground truth; otherwise `0`.
