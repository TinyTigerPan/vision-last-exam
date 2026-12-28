# Forensic Adhesive-Tape Stratigraphy & T-Junction Chronology

You are given six high-resolution top-down photographs of real flat canvases covered with overlapping webs of single-color adhesive masking/crepe tape (`/workspace/case_01.png` through `/workspace/case_06.png`).

On each canvas, a subset of target tape strips is marked with high-contrast circular letter badges (placed along open segments of each strip away from crossings, with a short pointer line onto thin strips where needed):

- `/workspace/case_01.png` — 5 target strips (`A`, `B`, `C`, `D`, `E`)
- `/workspace/case_02.png` — 6 target strips (`A`, `B`, `C`, `D`, `E`, `F`)
- `/workspace/case_03.png` — 6 target strips (`A`, `B`, `C`, `D`, `E`, `F`)
- `/workspace/case_04.png` — 6 target strips (`A`, `B`, `C`, `D`, `E`, `F`)
- `/workspace/case_05.png` — 5 target strips (`A`, `B`, `C`, `D`, `E`)
- `/workspace/case_06.png` — 5 target strips (`A`, `B`, `C`, `D`, `E`)

## Task

Each canvas was taped strictly one strip at a time onto the flat surface. Because physical adhesive tape adheres directly to the canvas and cannot slide underneath a previously stuck strip, every physical overlap seam and T-junction directly records strict chronological precedence:

- **Overlap seam (`+` or oblique crossing):** Where two strips cross, the **later** strip passes continuously over the **earlier** strip (preserving uninterrupted side edges, crepe-paper grain, raised paper-step shadows, or brighter/darker double-layer boundaries across the junction).
- **T-junction termination:** Where one strip ends squarely on top of or flush against a continuous crossing strip, the continuous strip was laid **earlier** and the terminating strip was laid **later** (often leaving a distinct cut or torn end tab resting on top of the earlier strip).

For every case (`case_01` through `case_06`), inspect the fine-grained overlap seams and T-junctions between the labeled strips (zooming into individual junctions as needed) and reconstruct the **exact unique chronological laying order** of the labeled strips from **earliest laid (first applied / bottom-most)** to **latest laid (last applied / top-most)**.

## Input & Output

- Input images: `/workspace/case_01.png` through `/workspace/case_06.png`
- Output file: `/workspace/answer.json`

Write a JSON object to `/workspace/answer.json` with this exact schema (replace every synthetic `<rank_k>` placeholder with the corresponding uppercase letter label, ordered from earliest laid strip to latest laid strip):

```json
{
  "cases": {
    "case_01": ["<1st>", "<2nd>", "<3rd>", "<4th>", "<5th>"],
    "case_02": ["<1st>", "<2nd>", "<3rd>", "<4th>", "<5th>", "<6th>"],
    "case_03": ["<1st>", "<2nd>", "<3rd>", "<4th>", "<5th>", "<6th>"],
    "case_04": ["<1st>", "<2nd>", "<3rd>", "<4th>", "<5th>", "<6th>"],
    "case_05": ["<1st>", "<2nd>", "<3rd>", "<4th>", "<5th>"],
    "case_06": ["<1st>", "<2nd>", "<3rd>", "<4th>", "<5th>"]
  }
}
```

## Grading Rules

- The JSON object must contain exactly one top-level key `"cases"` mapping the exact key set `"case_01"` through `"case_06"` (no missing, extra, duplicate, or whitespace-padded keys).
- Each case value must be a JSON array containing an exact permutation of that case's uppercase letter labels (`A`–`E` for `case_01`, `case_05`, `case_06`; `A`–`F` for `case_02`, `case_03`, `case_04`), ordered from earliest laid strip to latest laid strip, with no duplicates, missing labels, or whitespace padding.
- **Strict binary all-or-nothing grading:** reward is `1` if and only if all 6 cases match ground truth exactly; otherwise `0`.
