You are given ten silent, waist-down normal-speed flatground skateboarding clips (`/workspace/clip_01.mp4` through `/workspace/clip_10.mp4`, each `1280×720`, `59.94 fps`, `1.80 s`, `0` audio streams).

Each clip is a single continuous, uncut real-time shot showing a skateboarder rolling forward on flat concrete, popping the **trailing end (tail)** of the skateboard with their **back (trailing) foot**, flipping and/or rotating the board in mid-air with their **front (leading) foot** and **back foot**, and landing cleanly (every trick is a standard or switch trailing-foot-popped flatground flip trick; there are no nollie or fakie tricks).

### Stance-Normalized 3D Rigid-Body Conventions
For each clip, first establish the skater's active rolling body frame from the rolling approach and pop:
- **Forward ($\hat{x}$):** The horizontal direction in which the skater and skateboard roll along the ground before pop. The leading end of the board is the **nose** (under the front foot); the trailing end is the **tail** (under the back/pop foot).
- **Toe-side ($\hat{t}$) vs. Heel-side ($\hat{h} = -\hat{t}$):** Horizontal direction perpendicular to $\hat{x}$ toward which the skater's toes and knees face (**toe-side**) versus the opposite direction toward the skater's heels (**heel-side**). This convention normalizes both regular-footed and goofy-footed stances identically.
- **Roll direction (360° flip about the board's longitudinal axis):**
  - **Kickflip roll:** The top (griptape) surface initially rotates **toward heel-side** (equivalently, the toe-side edge rises and the bottom deck surface rolls up on the toe-side first).
  - **Heelflip roll:** The top (griptape) surface initially rotates **toward toe-side** (equivalently, the heel-side edge rises and the bottom deck surface rolls up on the heel-side first).
- **Yaw direction (horizontal shuvit spin about the vertical axis):**
  - **Backside yaw:** The **tail** initially swings **toward heel-side** while the **nose** swings **toward toe-side**.
  - **Frontside yaw:** The **tail** initially swings **toward toe-side** while the **nose** swings **toward heel-side**.

### Target Classes (6 Mutually Exclusive Labels)
Classify each clip into exactly one of the following six lowercase trick labels based on the board's total airborne 3D rotation from pop to landing:
- `"kickflip"`: `0°` yaw + `360°` kickflip roll
- `"heelflip"`: `0°` yaw + `360°` heelflip roll
- `"varial_kickflip"`: `180°` backside yaw + `360°` kickflip roll
- `"hardflip"`: `180°` frontside yaw + `360°` kickflip roll
- `"inward_heelflip"`: `180°` backside yaw + `360°` heelflip roll
- `"360_flip"`: `360°` backside yaw + `360°` kickflip roll

### Input & Output
- Input videos: `/workspace/clip_01.mp4` through `/workspace/clip_10.mp4`
- Output file: `/workspace/answer.json`

Write a single UTF-8 JSON object to `/workspace/answer.json` using this exact schema (replacing each `<trick_label>` placeholder with one of the six exact lowercase strings above):

```json
{
  "clips": {
    "clip_01": "<trick_label>",
    "clip_02": "<trick_label>",
    "clip_03": "<trick_label>",
    "clip_04": "<trick_label>",
    "clip_05": "<trick_label>",
    "clip_06": "<trick_label>",
    "clip_07": "<trick_label>",
    "clip_08": "<trick_label>",
    "clip_09": "<trick_label>",
    "clip_10": "<trick_label>"
  }
}
```

### Pass Rule
- Strict binary grading (`1` or `0`): all 10 clips must match the ground truth exactly (`10 / 10` exact match = `1`, otherwise `0`).
- Top-level JSON object must contain only the `"clips"` key; `"clips"` must contain the exact 10 keys `"clip_01"` through `"clip_10"` with no missing, extra, duplicate, or whitespace-padded keys, no `NaN`/`Infinity` constants, and every value must be one of the six exact lowercase strings listed above.
