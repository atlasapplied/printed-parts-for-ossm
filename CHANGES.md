# Changes

Each entry says what was changed, when, and in which file, as CERN-OHL-S v2 section 3.3(b) requires. The upstream source is given in each entry.

## 2026-12-26: five print files (STL) replaced (Atlas Applied Research Ltd)

The STEP files are unchanged. These STL files had surfaces missing, mostly the sloped faces of screw recesses, because of a fault in how they were exported. If you downloaded one before this date, please use the new one:

- parts/curved-front-debranded.stl
- parts/pitclamp-lower-v1.1-debranded.stl
- parts/pitclamp-lower-reinforced-debranded.stl
- parts/pitclamp-lower-reinforced-sidemount-3030-debranded.stl
- parts/pitclamp-mini-upper-debranded.stl

**Method:** [tools/step_to_stl.py](tools/step_to_stl.py), which refuses to write a mesh that is not closed or is more than 0.06 mm from the STEP at the centre of any triangle.

**Checks:** each new mesh is closed. At 4,000 test points per part, none was on the wrong side of the surface by more than 0.005 mm. Each slices without errors in Bambu Studio. None has been test printed yet.

## 2026-12-25: lettering removed from six community parts, one blank part added (Atlas Applied Research Ltd)

Published here on 26 December 2026. No other geometry was changed on purpose.

| File here | Upstream file | Change |
| --- | --- | --- |
| parts/one-hand-remote-board-interface-debranded.step | armpitMFG/OSSM-Parts @ c5626c7: `Remote Reimagined/Files/STEP/OSSM - Remote Reimagined - Board Interface V1.1.step` | The "OSSM" lettering beside the screen window was removed. |
| parts/pitclamp-mini-upper-debranded.step | armpitMFG/PitClamp-Mini @ 81e059d: `Files/Bases/STEP/PitClamp Mini - Common - Upper.step` | The "PITCLAMP -mini-" lettering on the outside of the jaw was removed. One mark about 1 mm across is left. |
| parts/pitclamp-lower-reinforced-debranded.step | KinkyMakers/OSSM-hardware @ e1ec381: `Printed Parts/OSSM Mods/PitClamp Mini Reinforced Standard/STEP/OSSM - Base - PitClamp Mini - Lower V1.1 - Reinforced.stp` | The "OSSM" lettering on the outside of the jaw was removed. The designer's "PITCLAMP -mini-", version and size marks on the mounting face were kept. |
| parts/pitclamp-lower-reinforced-sidemount-3030-debranded.step | KinkyMakers/OSSM-hardware @ e1ec381: `Printed Parts/OSSM Mods/PitClamp Mini Reinforced 3030 Hinges/STEP/OSSM - Base - PitClamp Mini - Lower V1.1 - Reinforced SideMount 3030.stp` | The same change as the reinforced lower above, with the same marks kept. |
| parts/remote-clip-debranded.step | researchanddesire/community-mods @ dea7e2d: `mods/ossm/ossm-remote-clip/cad/ossm-remote-clip.step` | The four lettering solids were removed. The clip body is unchanged. |
| parts/super-ossm-blank-cover-debranded.step | just-b-nsfw/Super-OSSM @ 86c47aa: `1. Super OSSM/PCB Housing/Step/Blank Cover.step` | The "Super OSSM" lettering, which is cut through the end face, was filled. |
| parts/backpack-faceplate-blank.step | armpitMFG/OSSM-Parts @ c5626c7: `OSSM v2 AIO PCB Backpack Mod/Files/Faceplates/OSSM v2 AIO PCB Backpack - Faceplate Template.step` | None: an exact copy of the designer's blank template. We added the STL. |

Each `.stl` is a mesh of the `.step` beside it.

**Method:** [tools/redraw_community_parts.py](tools/redraw_community_parts.py), using Open CASCADE defeaturing through CadQuery.

**Checks:** each of the six changed files is one valid solid, and pictures of each were compared with the original. None has been test printed yet.

## 2026-12-22: OSSM and Research and Desire branding removed (Atlas Applied Research Ltd)

The upstream source is https://github.com/researchanddesire/OSSM at commit a4a0400, under `hardware/cad/`.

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
