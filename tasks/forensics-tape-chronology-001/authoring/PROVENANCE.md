# Provenance & Forensic Solvability Proof — `forensics-tape-chronology-001`

- **Domain:** D12 Forensics & Authentication
- **Regime:** II. Hyper-Capacity
- **Task Premise:** Reconstruct the exact laying chronology of same-color adhesive masking/crepe tape webs on 6 real flat canvases (`case_01.png` .. `case_06.png`) using physical overlap seams, crepe-paper grain continuity, translucent double-opacity bands, paper-step cast shadows, and T-junction termination stratigraphy.
- **Zero-Leak Preprocessing:** All 6 workspace PNGs are cropped cleanly to the flat canvas (removing all YouTube channel logos such as `"two+art"`, `"GiBi"`, corner badges, hands, tools, and table borders), annotated solely with uniform high-contrast non-occluding circular royal-blue badges (`A`–`E` or `A`–`F`) placed far from every crossing, and re-encoded as stripped lossless RGB PNGs with zero metadata.
- **Uniqueness & Random-Guess Bound:**
  - Every case's target strip subset forms a strictly video-verified **Hamiltonian directed chain** $s_1 \prec s_2 \prec \dots \prec s_K$ in which every consecutive pair $(s_i, s_{i+1})$ intersects directly on the final PNG at a 4×-zoom-verified junction (`verification_sheet.jpg`).
  - Random-guess probability across all 6 cases:
    $$\left(\frac{1}{6!}\right)^3 \times \left(\frac{1}{5!}\right)^3 = \frac{1}{720^3 \times 120^3} = \frac{1}{644{,}972{,}544{,}000{,}000} \approx 1.55 \times 10^{-15}.$$

---

## Case-by-Case Provenance, Video Laying Timestamps & 4× Zoom Junction Evidence

### `case_01` — Red Crepe Masking Tape on White Canvas ($K = 5$)
- **Source Video:** https://www.youtube.com/watch?v=fYceoLi5pPQ
- **Channel / Title:** *Two Plus Art* — "Abstract Acrylic Painting (w/ Masking Tape) // Easy Painting for Beginners"
- **Native Resolution & Extracted Clean Frame:** `1920×1080` at `t = 03:16.50` (`196.50 s`, hand-free & paint-free overhead frame)
- **Crop:** Pure 1:1 native axis-aligned crop `(306, 86, 1444, 956)` → `1138×870` px
- **Ground-Truth Order (earliest → latest):** `["D", "A", "E", "C", "B"]`

| Rank | Label | Physical Strip Description | Video Laying Timestamp |
| :---: | :---: | :--- | :--- |
| 1 | `D` | Bottom horizontal border strip | `00:08.0 – 00:10.0` |
| 2 | `A` | Primary lower-left-to-bottom diagonal (`G1a`) | `00:21.0 – 00:24.0` |
| 3 | `E` | Longest central up-right diagonal (`G2c`) | `01:18.0 – 01:21.0` |
| 4 | `C` | Central down-right diagonal (`G3b`) | `02:02.0 – 02:06.0` |
| 5 | `B` | Upper rightward diagonal (`G5a`) | `02:41.0 – 02:44.0` |

- **Decisive Consecutive Junctions (coordinates on `workspace/case_01.png`, verified at 4× in `verification_sheet.jpg`):**
  1. `D ≺ A` @ `(584, 829)`: Diagonal strip `A` passes continuously over horizontal border `D` with crisp diagonal crepe edge and darker double-layer diagonal band.
  2. `A ≺ E` @ `(399, 539)`: Diagonal `E` terminates cleanly in a square T-junction overlap tab sitting directly on top of `A` with perpendicular crepe grain.
  3. `E ≺ C` @ `(604, 359)`: Diagonal `C` terminates cleanly in a square T-junction overlap tab resting directly on top of `E`.
  4. `C ≺ B` @ `(824, 589)`: Diagonal `B` terminates cleanly in a square T-junction overlap tab resting directly on top of `C`.

---

### `case_02` — Cream/Beige Masking Tape on White Canvas ($K = 6$)
- **Source Video:** https://www.youtube.com/watch?v=enQa89ARowE
- **Channel / Title:** *Shay Art* — "Masking Tape Painting On Canvas | Abstract Painting with Masking Tape Techniques For Beginners"
- **Native Resolution & Extracted Clean Frame:** `1920×1080` at `t = 02:08.60` (`128.60 s`, full-canvas hand-free & paint-free overhead frame; note every strip was immediately double-layered at its own laying time with zero out-of-order re-layering)
- **Crop / Rectification:** Minimal-angle 4-corner canvas rectification `[(406,66), (1618,82), (1650,966), (408,1034)]` → `1230×940` px (eliminates table/brush/bottles/scissors cleanly while preserving sub-pixel paper step edges)
- **Ground-Truth Order (earliest → latest):** `["C", "F", "A", "E", "B", "D"]`

| Rank | Label | Physical Strip Description | Video Laying Timestamp |
| :---: | :---: | :--- | :--- |
| 1 | `C` | Steep left-center top-to-bottom diagonal (`S1`) | `00:36.0 – 00:46.0` |
| 2 | `F` | Long mid-left-to-top-right diagonal (`S2`) | `00:50.0 – 00:58.0` |
| 3 | `A` | Center-to-bottom-right diagonal (`S3`) | `01:02.0 – 01:10.0` |
| 4 | `E` | Lower-center upward-right diagonal (`S4`) | `01:14.0 – 01:20.0` |
| 5 | `B` | Mid-right near-horizontal strip (`S8`) | `01:57.0 – 02:00.0` |
| 6 | `D` | Upper-right down-right diagonal (`S9`) | `02:01.0 – 02:06.0` |

- **Decisive Consecutive Junctions (coordinates on `workspace/case_02.png`, verified at 4× in `verification_sheet.jpg`):**
  1. `C ≺ F` @ `(337, 438)`: `F` terminates in a crisp straight cut end + cast paper shadow resting directly on top of continuous strip `C`.
  2. `F ≺ A` @ `(560, 280)`: `A` terminates in a crisp layered cut tab sitting directly on top of continuous strip `F`.
  3. `A ≺ E` @ `(804, 519)`: `E` terminates in a sharp oblique cut edge + shadow resting directly on top of `A`.
  4. `E ≺ B` @ `(787, 478)`: `B`'s crisp lower paper edge and left cut tab sit directly on top of the upper corner of `E` (as well as `A`).
  5. `B ≺ D` @ `(1103, 379)`: `D` crosses cleanly and continuously over `B` with uninterrupted diagonal side edges.

---

### `case_03` — White Translucent Masking Tape on Pitch-Black Canvas ($K = 6$)
- **Source Video:** https://www.youtube.com/watch?v=f3U96BwY1pQ
- **Channel / Title:** *Gibi Art - Acrylic Painting* — "Lanscape Painting Using Masking Tape / Easy Acrylic Painting for Beginners #10 / Satisfying ASMR"
- **Native Resolution & Extracted Clean Frame:** `1920×1080` at `t = 01:31.15` (`91.15 s`, hand-free & paint-free overhead frame)
- **Crop:** Pure 1:1 native axis-aligned crop `(426, 8, 1514, 1072)` → `1088×1064` px
- **Ground-Truth Order (earliest → latest):** `["E", "B", "F", "C", "D", "A"]`

| Rank | Label | Physical Strip Description | Video Laying Timestamp |
| :---: | :---: | :--- | :--- |
| 1 | `E` | Main tall tilted wide utility pole | `00:16.0 – 00:20.0` |
| 2 | `B` | Lower horizontal thin wire across full width | `00:53.0 – 00:54.5` |
| 3 | `F` | Swooping curved diagonal wire to bottom-right | `00:56.0 – 00:59.0` |
| 4 | `C` | Wide horizontal bridge/roof beam | `01:14.0 – 01:14.8` |
| 5 | `D` | Wide left slanted bridge leg | `01:15.5 – 01:17.0` |
| 6 | `A` | Wide bottom-left horizontal base bar | `01:18.5 – 01:20.0` |

- **Decisive Consecutive Junctions (coordinates on `workspace/case_03.png`, verified at 4× in `verification_sheet.jpg`):**
  1. `E ≺ B` @ `(259, 897)`: Horizontal wire `B` slices cleanly over wide pole `E` with continuous bright horizontal edges.
  2. `B ≺ F` @ `(874, 887)`: Curved diagonal wire `F` crosses cleanly over horizontal wire `B` with uninterrupted diagonal edges.
  3. `F ≺ C` @ `(719, 817)`: Wide horizontal beam `C` sits squarely over diagonal wire `F` (`F` is visibly attenuated beneath `C`'s continuous translucent white horizontal band).
  4. `C ≺ D` @ `(479, 817)`: Left slanted leg `D` terminates in a crisp bright rectangular cut tab resting squarely on top of `C`.
  5. `D ≺ A` @ `(334, 947)`: Bottom-left base bar `A` terminates in a crisp vertical cut edge resting squarely on top of `D`.

---

### `case_04` — Yellow Narrow Masking Tape on White Canvas ($K = 6$)
- **Source Video:** https://www.youtube.com/watch?v=dnC09xfO434
- **Channel / Title:** *Gibi Art - Acrylic Painting* — "Galaxy Abstract Painting with Masking Tape / Acrylic Painting for Beginners #172 / Satisfying ASMR"
- **Native Resolution & Extracted Clean Frame:** `1920×1080` at `t = 02:14.30` (`134.30 s`, straight-on hand-free & paint-free overhead frame)
- **Crop:** Pure 1:1 native axis-aligned crop `(418, 6, 1490, 1070)` → `1072×1064` px
- **Ground-Truth Order (earliest → latest):** `["B", "D", "A", "F", "C", "E"]`

| Rank | Label | Physical Strip Description | Video Laying Timestamp |
| :---: | :---: | :--- | :--- |
| 1 | `B` | Rightmost long steep top-to-bottom spine (`Y1`) | `00:30.0 – 00:44.0` |
| 2 | `D` | Upper-center up-right diagonal spine (`Y2`) | `00:47.0 – 00:49.0` |
| 3 | `A` | Mid-right horizontal spine (`Y3`) | `00:50.0 – 00:53.0` |
| 4 | `F` | Lower-right up-right diagonal spine (`Y4`) | `00:55.0 – 00:56.0` |
| 5 | `C` | Lower-right vertical bar (`Y5`) | `01:24.0 – 01:28.0` |
| 6 | `E` | Lower-right horizontal hatching strip (`Y6`) | `01:36.0 – 01:40.0` |

- **Decisive Consecutive Junctions (coordinates on `workspace/case_04.png`, verified at 4× in `verification_sheet.jpg`):**
  1. `B ≺ D` @ `(567, 599)`: `B` runs continuously from top edge to bottom edge while `D` terminates in a T-junction against `B`.
  2. `D ≺ A` @ `(572, 614)`: Horizontal spine `A` terminates with a crisp vertical cut edge and darker double-layer overlap tab resting squarely on top of `D` (and `B`).
  3. `A ≺ F` @ `(927, 614)`: `A` continues unbroken horizontally across the right side while diagonal `F` terminates in a T-junction flush against `A`'s lower edge.
  4. `F ≺ C` @ `(920, 694)`: `F` continues unbroken diagonally while vertical bar `C` terminates in a T-junction against `F`.
  5. `C ≺ E` @ `(927, 889)`: Horizontal strip `E` terminates with a crisp darker-yellow rectangular overlap tab resting squarely on top of vertical bar `C`.

---

### `case_05` — Green Crepe Masking Tape on White Canvas ($K = 5$)
- **Source Video:** https://www.youtube.com/watch?v=sbK5f49dfYo
- **Channel / Title:** *I am an Artist* — "[Tape Resist Art] Let’s make Diamond Wall Art! I Tape Canvas Painting tutorial step by step"
- **Native Resolution & Extracted Clean Frame:** `1920×1080` at `t = 01:58.00` (`118.00 s`, hand-free & paint-free overhead frame)
- **Crop:** Pure 1:1 native axis-aligned crop `(308, 76, 1572, 1014)` → `1264×938` px
- **Ground-Truth Order (earliest → latest):** `["A", "D", "B", "E", "C"]`

| Rank | Label | Physical Strip Description | Video Laying Timestamp |
| :---: | :---: | :--- | :--- |
| 1 | `A` | Diamond upper-left outer edge (`T2`) | `00:52.0 – 01:00.0` |
| 2 | `D` | Diamond lower-left outer edge (`T5`) | `01:16.0 – 01:20.0` |
| 3 | `B` | Diamond inner horizontal crown bar (`T8`) | `01:33.0 – 01:34.0` |
| 4 | `E` | Inner crown V-left diagonal (`T9`) | `01:35.0 – 01:36.0` |
| 5 | `C` | Inner crown V-right diagonal (`T10`) | `01:37.0 – 01:38.0` |

- **Decisive Consecutive Junctions (coordinates on `workspace/case_05.png`, verified at 4× in `verification_sheet.jpg`):**
  1. `A ≺ D` @ `(282, 379)`: At the left diamond tip, `D`'s straight upper-right diagonal edge cuts cleanly on top of `A`.
  2. `D ≺ B` @ `(307, 379)`: Horizontal bar `B`'s crisp rectangular left cut end sits squarely on top of `D` (and `A`).
  3. `B ≺ E` @ `(537, 369)`: Diagonal `E` terminates with a crisp oblique cut end and dark paper-step shadow resting squarely on top of horizontal bar `B`.
  4. `E ≺ C` @ `(607, 224)`: At the inner crown apex, `C`'s continuous diagonal left edge slices cleanly on top of `E`.

---

### `case_06` — White Torn-End Translucent Masking Tape on Pitch-Black Canvas ($K = 5$)
- **Source Video:** https://www.youtube.com/watch?v=dP8c6v6XX9U
- **Channel / Title:** *Gibi Art - Acrylic Painting* — "Rainbow Abstract Painting with Masking Tape / Acrylic Painting for Beginners #09 / Satisfying ASMR"
- **Native Resolution & Extracted Clean Frame:** `1920×1080` at `t = 01:01.75` (`61.75 s`, hand-free & paint-free overhead frame)
- **Crop:** Pure 1:1 native axis-aligned crop `(506, 108, 1404, 998)` → `898×890` px
- **Ground-Truth Order (earliest → latest):** `["E", "C", "A", "B", "D"]`

| Rank | Label | Physical Strip Description | Video Laying Timestamp |
| :---: | :---: | :--- | :--- |
| 1 | `E` | Top horizontal border strip | `00:04.0 – 00:07.0` |
| 2 | `C` | Right vertical border strip | `00:08.5 – 00:11.5` |
| 3 | `A` | Main corner-to-corner bottom-left-to-top-right diagonal | `00:17.5 – 00:18.0` |
| 4 | `B` | Upper-rightmost top-left-to-bottom-right diagonal (`Perp3`) | `00:31.0 – 00:32.5` |
| 5 | `D` | Upper-right down-left diagonal (`UR1`) | `00:43.0 – 00:46.0` |

- **Decisive Consecutive Junctions (coordinates on `workspace/case_06.png`, verified at 4× in `verification_sheet.jpg`):**
  1. `E ≺ C` @ `(866, 24)`: At the top-right corner, `C`'s bright vertical left edge runs continuously up to the top canvas edge over horizontal border `E`.
  2. `C ≺ A` @ `(862, 30)`: Main diagonal `A` crosses directly over right border `C` at the top-right corner with a crisp continuous diagonal upper-left edge and bright overlap zone.
  3. `A ≺ B` @ `(564, 317)`: Diagonal `B` terminates with a high-contrast brighter double-opacity jagged torn paper end resting squarely on top of continuous diagonal `A`.
  4. `B ≺ D` @ `(509, 253)`: Diagonal `D` terminates with a high-contrast brighter double-opacity jagged torn paper end resting squarely on top of continuous diagonal `B`.
