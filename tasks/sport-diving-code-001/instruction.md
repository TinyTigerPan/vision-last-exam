You are given ten silent, full-speed live broadcast competition diving clips (`/workspace/clip_01.mp4` through `/workspace/clip_10.mp4`, each `1568×1080`, `50 fps`, `0` audio streams).

Each clip shows a single continuous, uncut live dive from either the 3 m springboard or the 10 m platform, running from pre-takeoff stance, hurdle, or stationary handstand through complete water entry.

For each clip, decode the exact official **World Aquatics (FINA) dive code** (an uppercase 3- or 4-digit code followed by a single uppercase body-position letter `A`, `B`, `C`, or `D`) according to the official World Aquatics numbering grammar:

### Official World Aquatics (FINA) Dive-Code Grammar
1. **Non-twisting dives — Groups 1–4** (`<G>0<S><P>`, 3 digits + 1 letter, e.g., `103B`):
   - `<G>` = Takeoff group & pitch rotation direction:
     - `1` = **Forward** (facing water, rotating forward away from board/platform)
     - `2` = **Back** (back to water, rotating backward away from board/platform)
     - `3` = **Reverse** (facing water, rotating backward toward board/platform)
     - `4` = **Inward** (back to water, rotating forward toward board/platform)
   - 2nd digit = `0` for standard non-flying dives (`1` only for flying dives).
   - `<S>` = Total count of **half-somersaults** (`180°` pitch revolutions from upright takeoff to vertical entry; e.g., `3` = 1½, `5` = 2½, `7` = 3½, `9` = 4½ somersaults).
   - `<P>` = Body position: `A` (Straight — no bend at hips or knees), `B` (Pike — bent at hips, knees straight), or `C` (Tuck — hips and knees tightly bent).

2. **Twisting dives — Group 5** (`5<D><S><T><P>`, 4 digits + 1 letter, e.g., `5132D`):
   - 1st digit = `5` (Twisting group).
   - `<D>` = Takeoff and initial somersault direction (`1` = Forward, `2` = Back, `3` = Reverse, `4` = Inward).
   - `<S>` = Total count of **half-somersaults** (`180°` pitch revolutions).
   - `<T>` = Total count of **half-twists** (`180°` longitudinal body rotations around the spine axis; e.g., `2` = 1, `3` = 1½, `4` = 2, `5` = 2½, `6` = 3, `7` = 3½ twists).
   - `<P>` = Official World Aquatics position rule for Group 5:
     - If `<S>` is `2` or `3` (`1` or `1½` somersaults): **always `D` (Free)**.
     - If `<S>` is `4` or greater (`2` or more somersaults): **`B` (Pike)** or **`C` (Tuck)** according to the non-twisting somersault body shape (never `D`).
     - If `<S>` is `1` (`½` somersault): `A`, `B`, or `C`.

3. **Armstand dives — Group 6** (platform dives beginning from a stationary handstand on the edge):
   - **Without twists** (`6<D><S><P>`, 3 digits + 1 letter): 1st digit = `6`, `<D>` = direction (`1` = Forward pitch away from platform, `2` = Back pitch away from platform, `3` = Reverse pitch toward platform), `<S>` = total count of half-somersaults from inverted handstand to vertical entry (even integer for head-first entry: `4` = 2 somersaults, `6` = 3 somersaults), and `<P>` ∈ `{A, B, C}`.
   - **With twists** (`6<D><S><T>D`, 4 digits + `D`, e.g., `6122D`): 1st digit = `6`, `<D>` ∈ `{1, 2, 3}`, `<S>` = total count of half-somersaults, `<T>` = total count of half-twists, and position letter is **always `D` (Free)** under World Aquatics regulations.

### Input & Output
- Input videos: `/workspace/clip_01.mp4` through `/workspace/clip_10.mp4`
- Output file: `/workspace/answer.json`

Write a single JSON object to `/workspace/answer.json` with this exact schema (replacing every synthetic placeholder with the exact uppercase World Aquatics dive code):

```json
{
  "clips": {
    "clip_01": "<fina_dive_code>",
    "clip_02": "<fina_dive_code>",
    "clip_03": "<fina_dive_code>",
    "clip_04": "<fina_dive_code>",
    "clip_05": "<fina_dive_code>",
    "clip_06": "<fina_dive_code>",
    "clip_07": "<fina_dive_code>",
    "clip_08": "<fina_dive_code>",
    "clip_09": "<fina_dive_code>",
    "clip_10": "<fina_dive_code>"
  }
}
```

### Pass Rule
- Strict binary grading (`1` or `0`): all 10 clips must exactly match the official World Aquatics / OMEGA competition dive code (`10 / 10` exact match = `1`, otherwise `0`).
- The top-level object must contain only the `"clips"` key; `"clips"` must contain the exact 10 keys `"clip_01"` through `"clip_10"` with no missing, duplicate, whitespace-padded, or extra keys, and every value must be an exact uppercase code string with no leading/trailing whitespace.
