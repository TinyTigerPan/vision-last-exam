# Cross-Page Text-Disjoint Chinese Handwriting Micro-Ductus Attribution

You are given **32 standardized high-resolution grayscale scans** of contemporary Simplified Chinese neat regular-running handwriting (*Xingkai* / 行楷) in `/workspace/assets/`:

- **Reference Writer Gallery (16 distinct writers):** `/workspace/assets/writer_01.png` through `/workspace/assets/writer_16.png`
- **Blind Questioned Excerpts (16 excerpts):** `/workspace/assets/excerpt_01.png` through `/workspace/assets/excerpt_16.png`

## Acquisition & Anti-Shortcut Standardization

- **Homologous cohort & zero shared characters:** All 16 writers belong to a single homogeneous cohort of contemporary adult Simplified Chinese writers producing neat everyday ballpoint *Xingkai* on identical pen-and-paper hardware at 300 dpi. Every reference scan (`writer_01.png`..`writer_16.png`) displays two clean lines from the **same** Chinese news passage (Page 14), removing topic and character-density shortcuts. Every blind excerpt (`excerpt_01.png`..`excerpt_16.png`) contains **4 to 5 pure Chinese characters** (zero punctuation, zero digits) from a **different** page (Pages 15–18) sharing **zero characters** with any of the 16 reference scans.
- **Strict standardization across all 32 images:**
  - All 16 references are `1240 x 240` 8-bit grayscale (`L`) PNGs; all 16 blind excerpts are `440 x 124` 8-bit grayscale (`L`) PNGs, with pure white (`255`) background and zero metadata.
  - Every scan uses zero-rotation single-pass Lanczos scaling to identical median single-character height (`52 px`), uniform reference pitch (`110 px`), continuous stroke-width calibration, blind monotonic ink-percentile contrast normalization, and identical optical PSF equalization—eliminating size, thickness, brightness, histogram, pen-grain, and spectral shortcuts while preserving genuine sub-character stroke geometry and relative intra-stroke pressure order.

## Task

For each blind excerpt (`excerpt_01` through `excerpt_16`), identify its **exact source writer ID** (`writer_01` through `writer_16`).

Because zero characters are shared with the references, perform fine-grained **sub-character microscopic ductus** attribution: compare stroke-entry flicks, horizontal upward tilt (*kangjian*), turning corner sharpness vs. rounding (*zhe*), hook angle/tension (*gou*), diagonal sweep tapering (*pie*/*na*), dot morphology, enclosure closure habits, structural proportions, and relative intra-stroke pressure cadence.

### Attribution Rules

1. **Non-bijective gallery with repeats and unused distractors:** Not a 1-to-1 matching problem. Any gallery writer may author **zero** (unused homologous distractor), **one**, or **multiple** excerpts across `excerpt_01`..`excerpt_16`.
2. **Text-disjoint repeats:** When a writer appears more than once among `excerpt_01`..`excerpt_16`, their excerpts come from separate handwritten pages and share zero characters with each other and zero characters with the references.

## Output Format

Write `/workspace/answer.json` as strict UTF-8 JSON with a single top-level key `"attributions"` mapping `excerpt_01`..`excerpt_16` to writer IDs from `writer_01`..`writer_16` (replace every placeholder):

```json
{
  "attributions": {
    "excerpt_01": "<writer_id>",
    "excerpt_02": "<writer_id>",
    "excerpt_03": "<writer_id>",
    "excerpt_04": "<writer_id>",
    "excerpt_05": "<writer_id>",
    "excerpt_06": "<writer_id>",
    "excerpt_07": "<writer_id>",
    "excerpt_08": "<writer_id>",
    "excerpt_09": "<writer_id>",
    "excerpt_10": "<writer_id>",
    "excerpt_11": "<writer_id>",
    "excerpt_12": "<writer_id>",
    "excerpt_13": "<writer_id>",
    "excerpt_14": "<writer_id>",
    "excerpt_15": "<writer_id>",
    "excerpt_16": "<writer_id>"
  }
}
```

## Grading Rules

- Root JSON must have only `"attributions"` with exact keys `excerpt_01`..`excerpt_16` (no missing, extra, duplicate, or whitespace-padded keys).
- Every value must be a lowercase string strictly in `writer_01`..`writer_16` (no whitespace padding).
- **Strict binary `{0, 1}` grading:** `reward = 1` iff all 16/16 excerpts match ground truth; otherwise `0`.
