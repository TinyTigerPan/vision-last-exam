The silent video `/workspace/input.mp4` is 640x540 at 30 fps. It contains eight short clips cut from one continuous stationary-camera slow-motion recording of water droplets ejected from a vibrating tuning fork in a glass bowl. The clips are separated by short all-black gaps and are numbered 1 through 8 by their appearance order in the input video. Audio is absent.

In every clip, the interior of the water bowl is covered by a solid black elliptical mask, leaving only the rim edge and the airborne splash droplets visible above and beside the bowl. The eight clips were extracted as non-overlapping equal-length windows separated by unshown inter-clip temporal gaps of varying duration, and then randomly shuffled.

Using only the visible airborne droplet trajectories, recover the eight clips' original chronological order from earliest to latest in the source recording. Treat the black gaps strictly as separators, not as clips, and do not use clip appearance order as a guess.

Write your answer to `/workspace/answer.json` as a JSON object with exactly one top-level key `"ascending_order"` and no extra keys:

```json
{
  "ascending_order": [<int>, <int>, <int>, <int>, <int>, <int>, <int>, <int>]
}
```

Requirements:
- `ascending_order` must be a permutation of the integers `1` through `8`, listed from the earliest source clip to the latest source clip.
- No duplicate JSON keys, whitespace-padded keys, or extra fields are permitted.
- Grading is strict binary `{0, 1}`: `reward = 1` if and only if all eight clip IDs match the exact chronological order.
