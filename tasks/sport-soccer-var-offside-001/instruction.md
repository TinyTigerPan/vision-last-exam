You are given sixteen silent wide-angle broadcast soccer clips (`/workspace/clip_01.mp4` through `/workspace/clip_16.mp4`, each `1920×672`, `25 fps`, `0` audio streams).

Each clip shows a single continuous, uncut live attacking sequence ending shortly after a decisive pass, cross, free kick, or shot by an attacking player—strictly before the outcome of the attack or any referee/VAR decision.

For each clip, determine the official IFAB Law 11 / VAR offside verdict (`"onside"` or `"offside"`) for the active attacking player who plays, receives, challenges for, or follows up the ball from that decisive teammate pass/shot:
- Offside position is evaluated at the exact moment of first ball contact by the teammate who plays or shoots the ball (including rebounds off the goalpost or goalkeeper saves, where the shooter's strike frame governs).
- Any playable body part (head, torso, or leg/foot—excluding arms and hands up to the bottom of the armpit) nearer to the opponents' goal line than both the ball and the second-last opponent (typically the deepest outfield defender when the goalkeeper is behind) constitutes an offside position.
- A player in their own half of the field of play (not past the halfway line) at the moment of ball contact is always `"onside"`.

### Input & Output
- Input videos: `/workspace/clip_01.mp4` through `/workspace/clip_16.mp4`
- Output file: `/workspace/answer.json`

Write a single JSON object to `/workspace/answer.json` with this exact schema (replacing placeholders with exact lowercase `"onside"` or `"offside"`):

```json
{
  "decisions": {
    "clip_01": "<onside_or_offside>",
    "clip_02": "<onside_or_offside>",
    "clip_03": "<onside_or_offside>",
    "clip_04": "<onside_or_offside>",
    "clip_05": "<onside_or_offside>",
    "clip_06": "<onside_or_offside>",
    "clip_07": "<onside_or_offside>",
    "clip_08": "<onside_or_offside>",
    "clip_09": "<onside_or_offside>",
    "clip_10": "<onside_or_offside>",
    "clip_11": "<onside_or_offside>",
    "clip_12": "<onside_or_offside>",
    "clip_13": "<onside_or_offside>",
    "clip_14": "<onside_or_offside>",
    "clip_15": "<onside_or_offside>",
    "clip_16": "<onside_or_offside>"
  }
}
```

### Pass Rule
- Strict binary grading (`1` or `0`): all 16 clip verdicts must exactly match the official VAR / Semi-Automated Offside Technology (SAOT) ground truth (`16 / 16` exact match = `1`, otherwise `0`).
- Top-level object must contain only the `"decisions"` key; `"decisions"` must contain the exact 16 keys `"clip_01"` through `"clip_16"` with no missing, duplicate, whitespace-padded, or extra keys, and every value must be an exact lowercase string (`"onside"` or `"offside"`).
