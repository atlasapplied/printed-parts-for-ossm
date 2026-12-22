# Printed parts for OSSM: Atlas Applied Research

This repository is the source location (CERN-OHL-S v2, section 4) for the 3D-printed parts that Atlas Applied Research Ltd makes and sells for the OSSM open-source linear actuator.

**Not made, endorsed or sold by Research and Desire / R+D Labs.** "OSSM" is used here only to say what the parts fit.

## What is here

We changed four parts, and the files here are our changed versions. The only change was removing the "OSSM" and Research and Desire branding, as the upstream `LICENSE` asks of derivatives. The fit and function are meant to be the same as upstream.

| Part | STEP (editable) | STL (print) | Upstream file (researchanddesire/OSSM @ `a4a0400`) |
| --- | --- | --- | --- |
| Actuator body cover | [parts/body-cover-debranded.step](parts/body-cover-debranded.step) | [STL](parts/body-cover-debranded.stl) | `hardware/cad/actuator/body-cover.step` |
| Curved one-piece actuator front (by Lucy Chapar) | [parts/curved-front-debranded.step](parts/curved-front-debranded.step) | [STL](parts/curved-front-debranded.stl) | `hardware/cad/actuator/curved-front/ossm-one-piece-front-actuator-body.step` |
| PitClamp Mini lower v1.1 | [parts/pitclamp-lower-v1.1-debranded.step](parts/pitclamp-lower-v1.1-debranded.step) | [STL](parts/pitclamp-lower-v1.1-debranded.stl) | `hardware/cad/stand/pitclamp-lower-v1.1.step` |
| Stand hinge: active lower clamp | [parts/active-lower-debranded.step](parts/active-lower-debranded.step) | [STL](parts/active-lower-debranded.stl) | `hardware/cad/stand/lower-pivot/active-lower.step` |

- **What changed in each file, and when:** [CHANGES.md](CHANGES.md).
- **The original notices:** [NOTICE.md](NOTICE.md).
- **The licence:** [LICENSE](LICENSE), CERN-OHL-S v2.
- **How the changes were made:** the script is in [tools/redraw_all.py](tools/redraw_all.py) (CadQuery 2.8 / Open CASCADE).

The active lower clamp keeps its upstream decorative ring inlays as separate solids, so it can still be printed in two colours.

## Parts we print without changes

Every other part we sell is printed unchanged from the upstream files at [researchanddesire/OSSM @ a4a0400](https://github.com/researchanddesire/OSSM/tree/a4a0400/hardware/cad). Those files are the complete source for those parts. If we change any further part, its changed source will be added here with a dated entry in [CHANGES.md](CHANGES.md) before we sell it.

## Printing

The STLs are not reoriented: they are in the STEP coordinates. Orient each part as the upstream print notes say.

Upstream recommends 6 walls and 15 % infill for structural parts. On a Bambu Lab H2S (0.4 mm nozzle, 0.20 mm layers) the four parts take roughly these times:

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
