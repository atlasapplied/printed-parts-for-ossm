# Changes

Each entry says what was changed, when, and in which file, as CERN-OHL-S v2 section 3.3(b) requires. The upstream source is https://github.com/researchanddesire/OSSM at commit a4a0400, under `hardware/cad/`.

## 2026-12-22: OSSM and Research and Desire branding removed (Atlas Applied Research Ltd)

In every part the only change is that the branding was removed. No other geometry was changed on purpose.

| File here | Upstream file | Change |
| --- | --- | --- |
| parts/body-cover-debranded.step | actuator/body-cover.step | The "OSSM" and R+D lettering engraved 0.1 mm into the top face was filled flush. |
| parts/curved-front-debranded.step | actuator/curved-front/ossm-one-piece-front-actuator-body.step (by Lucy Chapar) | The 16 flush colour inlays ("OSSM.TECH" and the R+D logo) were merged into the housing as one solid. The top is now plain in any single colour. |
| parts/pitclamp-lower-v1.1-debranded.step | stand/pitclamp-lower-v1.1.step | The "OSSM" raised 0.5 mm on the outside of the jaw was removed, back to the jaw's 49.3 mm radius. The engraved lettering on the side of the arm was filled. |
| parts/active-lower-debranded.step | stand/lower-pivot/active-lower.step | The "OSSM" raised 0.5 mm on the outside of the jaw was removed. The nine decorative ring inlays were kept as separate solids. |

Each `.stl` is a mesh of the `.step` beside it.

**Method:** [tools/redraw_all.py](tools/redraw_all.py), using Open CASCADE defeaturing and boolean fusion through CadQuery 2.8.

**Checks:** every output is a valid solid. The active lower clamp keeps its separate inlay solids. For the curved front, a mesh-volume check gives exactly the housing plus its inlays, 113,352 mm³.
