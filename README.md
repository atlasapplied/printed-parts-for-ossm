# Printed parts for OSSM: Atlas Applied Research

This repository is the source location (CERN-OHL-S v2, section 4) for the 3D-printed parts that Atlas Applied Research Ltd makes and sells for the OSSM open-source linear actuator.

**Not made, endorsed or sold by Research and Desire / R+D Labs.** "OSSM" is used here only to say what the parts fit.

## What is here

These are our changed versions of ten parts, plus one blank part we have not changed. The only change was removing lettering: the "OSSM" and Research and Desire branding, as the upstream `LICENSE` asks of derivatives, and on one clamp part the product name. The fit and function are meant to be the same as upstream.

| Part | STEP (editable) | STL (print) | Upstream file (researchanddesire/OSSM @ `a4a0400`) |
| --- | --- | --- | --- |
| Actuator body cover | [parts/body-cover-debranded.step](parts/body-cover-debranded.step) | [STL](parts/body-cover-debranded.stl) | `hardware/cad/actuator/body-cover.step` |
| Curved one-piece actuator front (by Lucy Chapar) | [parts/curved-front-debranded.step](parts/curved-front-debranded.step) | [STL](parts/curved-front-debranded.stl) | `hardware/cad/actuator/curved-front/ossm-one-piece-front-actuator-body.step` |
| PitClamp Mini lower v1.1 | [parts/pitclamp-lower-v1.1-debranded.step](parts/pitclamp-lower-v1.1-debranded.step) | [STL](parts/pitclamp-lower-v1.1-debranded.stl) | `hardware/cad/stand/pitclamp-lower-v1.1.step` |
| Stand hinge: active lower clamp | [parts/active-lower-debranded.step](parts/active-lower-debranded.step) | [STL](parts/active-lower-debranded.stl) | `hardware/cad/stand/lower-pivot/active-lower.step` |

### Community parts (added 26 December 2026)

| Part | Design by | STEP (editable) | STL (print) | Upstream repository |
| --- | --- | --- | --- | --- |
| One-hand remote board interface, v1.1 | armpitMFG and the OSSM project | [STEP](parts/one-hand-remote-board-interface-debranded.step) | [STL](parts/one-hand-remote-board-interface-debranded.stl) | [armpitMFG/OSSM-Parts @ c5626c7](https://github.com/armpitMFG/OSSM-Parts/tree/c5626c7f026bef4d33e5df1148898bc53d1cff67) |
| PitClamp Mini upper | armpitMFG | [STEP](parts/pitclamp-mini-upper-debranded.step) | [STL](parts/pitclamp-mini-upper-debranded.stl) | [armpitMFG/PitClamp-Mini @ 81e059d](https://github.com/armpitMFG/PitClamp-Mini/tree/81e059dedff43f51d8923a464bef71d6fbc370c8) |
| PitClamp Mini lower v1.1, reinforced | armpitMFG and the OSSM project | [STEP](parts/pitclamp-lower-reinforced-debranded.step) | [STL](parts/pitclamp-lower-reinforced-debranded.stl) | [KinkyMakers/OSSM-hardware @ e1ec381](https://github.com/KinkyMakers/OSSM-hardware/tree/e1ec38192a64895c56bd58e0e4993b218c1046f9) |
| PitClamp Mini lower v1.1, reinforced 3030 side mount | armpitMFG and the OSSM project | [STEP](parts/pitclamp-lower-reinforced-sidemount-3030-debranded.step) | [STL](parts/pitclamp-lower-reinforced-sidemount-3030-debranded.stl) | [KinkyMakers/OSSM-hardware @ e1ec381](https://github.com/KinkyMakers/OSSM-hardware/tree/e1ec38192a64895c56bd58e0e4993b218c1046f9) |
| Wireless remote clip | Research and Desire | [STEP](parts/remote-clip-debranded.step) | [STL](parts/remote-clip-debranded.stl) | [researchanddesire/community-mods @ dea7e2d](https://github.com/researchanddesire/community-mods/tree/dea7e2dae775216dba086ec8cd7b6943eec1f30b) |
| Super OSSM blank cover | just_b | [STEP](parts/super-ossm-blank-cover-debranded.step) | [STL](parts/super-ossm-blank-cover-debranded.stl) | [just-b-nsfw/Super-OSSM @ 86c47aa](https://github.com/just-b-nsfw/Super-OSSM/tree/86c47aa660bccc993623b064e0d4818210281e60) |
| Controller backpack blank faceplate (shape unchanged) | armpitMFG and the OSSM project, with viiiwonder and LuukvdBeemt | [STEP](parts/backpack-faceplate-blank.step) | [STL](parts/backpack-faceplate-blank.stl) | [armpitMFG/OSSM-Parts @ c5626c7](https://github.com/armpitMFG/OSSM-Parts/tree/c5626c7f026bef4d33e5df1148898bc53d1cff67) |

These seven have not been test printed yet.

- **What changed in each file, and when:** [CHANGES.md](CHANGES.md).
- **The original notices:** [NOTICE.md](NOTICE.md).
- **The licence:** [LICENSE](LICENSE), CERN-OHL-S v2.
- **How the changes were made:** the scripts are [tools/redraw_all.py](tools/redraw_all.py) and [tools/redraw_community_parts.py](tools/redraw_community_parts.py) (CadQuery / Open CASCADE). Five STLs were re-exported on 26 December 2026 with [tools/step_to_stl.py](tools/step_to_stl.py), because the first ones had surfaces missing.

The active lower clamp keeps its upstream decorative ring inlays as separate solids, so it can still be printed in two colours.

## Parts we print without changes

Standard parts we have not changed are printed from the upstream files at [researchanddesire/OSSM @ a4a0400](https://github.com/researchanddesire/OSSM/tree/a4a0400/hardware/cad). Community parts we have not changed are printed from their designers' own files. Those files are the complete source for those parts. If we change any further part, its changed source will be added here with a dated entry in [CHANGES.md](CHANGES.md) before we sell it.

## Printing

The STLs are not reoriented: they are in the STEP coordinates. Orient each part as the upstream print notes say.

Upstream recommends 6 walls and 15 % infill for structural parts. On a Bambu Lab H2S (0.4 mm nozzle, 0.20 mm layers) the first four parts take roughly these times:

| Part | Time |
| --- | --- |
| Actuator body cover | 1.4 h |
| Curved one-piece front | 5.1 h |
| PitClamp lower | 4.6 h |
| Active lower clamp | 5.4 h |

## Pictures (after the change)

| Body cover | Curved front |
| --- | --- |
| ![](images/body-cover-iso.png) | ![](images/curved-front-iso.png) |

| PitClamp lower v1.1 | Active lower clamp |
| --- | --- |
| ![](images/pitclamp-lower-v1.1-iso.png) | ![](images/active-lower-iso.png) |

## Licence

Copyright of the original design remains with its authors; see [NOTICE.md](NOTICE.md). These modified files are licensed under the CERN Open Hardware Licence Version 2 – Strongly Reciprocal ([LICENSE](LICENSE)).

They are provided "as is", without any warranty, as sections 6 and 7 of the licence say.
