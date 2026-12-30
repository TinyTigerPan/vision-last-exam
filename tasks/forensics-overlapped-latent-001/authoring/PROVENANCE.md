# Provenance -- `forensics-overlapped-latent-001`

- **Source:** Tsinghua Latent Overlapped Fingerprint Database (TLOFD, `https://ivg.au.tsinghua.edu.cn/dataset/TLOFD.php`), non-commercial academic/educational (`Academic-Research-NonCommercial-TLOFD`).
- **Ref:** J. Feng, Y. Shi, J. Zhou, *IEEE TIFS* 7(5):1498-1510, 2012.
- **Physical GT:** Each lift was physically pressed by two known fingers over one spot on white paper, black-powder brushed, and scanned at `500 ppi`, paired with `500 ppi` optical templates and official component masks (`mask/*_{1,2}.bmp`), verified via pixel-level red-cyan ridge-lock alignment.
- **Assets:** 12 plain refs (`ref_01..12`, `512x640`) + 10 lifts (`case_01..10`, `680x596`), `500 ppi`, 8-bit `L` PNG, zero metadata, `3.68 MiB`, `strict_zero_face`.

## Reference Map (`ref` -> `template/*.bmp`)

`01->06`, `02->00`, `03->02*`, `04->10`, `05->11`, `06->01`, `07->07`, `08->16`, `09->12`, `10->15`, `11->05`, `12->17*` (`*` unused distractor).

## Blind Cases (10 Physical Lifts)

| Case | GT Pair | TLOFD | Rot | IoU | Angles (deg) |
|---|---|---|---:|---:|---|
| `case_01` | `ref_07, ref_11` | `05+07_3` | 0 | 0.400 | `281.0, 1.5` |
| `case_02` | `ref_05, ref_08` | `16+11_2` | 180 | 0.328 | `180.0, 193.0` |
| `case_03` | `ref_05, ref_09` | `11+12_1` | 0 | 0.240 | `346.0, 9.0` |
| `case_04` | `ref_02, ref_02` | `00+00_3` | 180 | 0.341 | `239.0, 226.5` (2x) |
| `case_05` | `ref_01, ref_06` | `06+01_2` | 0 | 0.334 | `352.5, 23.5` |
| `case_06` | `ref_05, ref_10` | `15+11_3` | 180 | 0.254 | `141.0, 198.0` |
| `case_07` | `ref_01, ref_11` | `05+06_3` | 0 | 0.252 | `235.5, 357.0` |
| `case_08` | `ref_05, ref_05` | `11+11_1` | 0 | 0.223 | `31.0, 308.5` (2x) |
| `case_09` | `ref_01, ref_02` | `06+00_3` | 180 | 0.265 | `155.5, 245.0` |
| `case_10` | `ref_04, ref_10` | `15+10_2` | 180 | 0.210 | `154.0, 256.0` |
