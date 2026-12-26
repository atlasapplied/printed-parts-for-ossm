"""Remove lettering from six community parts (Atlas Applied Research Ltd, 25-Dec-2026).
Lettering faces are removed with Open CASCADE defeaturing, so cut lettering fills and raised lettering goes.
Licence: CERN-OHL-S v2. Input: clones of the repositories named in CHANGES.md, at the commits given there, as
files/github/<owner>__<repo> beside the folder that holds this script. Usage: python redraw_community_parts.py <name>
The outputs are the files in parts/ whose names end in "-debranded".
"""
import pathlib, sys
import cadquery as cq
from OCP.BRepAlgoAPI import BRepAlgoAPI_Defeaturing
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.TopTools import TopTools_ListOfShape

H = pathlib.Path(__file__).resolve().parent
G = H.parent / "files/github"
KP = "KinkyMakers__OSSM-hardware/Printed Parts/OSSM Mods/"
PC = "armpitMFG__PitClamp-Mini/Files/Bases/STEP/PitClamp Mini - "
JAW = (43.5, 51, -25, 33, 7.5, 20.5, 100)
# name: (source, [(xmin,xmax,ymin,ymax,zmin,zmax,max face area)])
JOBS = {
    "one-hand-remote-board-interface": ("armpitMFG__OSSM-Parts/Remote Reimagined/Files/STEP/OSSM - Remote Reimagined - Board Interface V1.1.step",
        [(49, 71, -97, -91, 7.6, 8.15, 30)]),
    "pitclamp-mini-upper": (PC + "Common - Upper.step", [(-60, -12.3, -5, 65, 3.5, 12.2, 60)]),
    "pitclamp-lower-reinforced": (KP + "PitClamp Mini Reinforced Standard/STEP/OSSM - Base - PitClamp Mini - Lower V1.1 - Reinforced.stp",
        [JAW]),
    "pitclamp-lower-reinforced-sidemount-3030": (KP + "PitClamp Mini Reinforced 3030 Hinges/STEP/OSSM - Base - PitClamp Mini - Lower V1.1 - Reinforced SideMount 3030.stp",
        [JAW]),
    "remote-clip": ("researchanddesire__community-mods/mods/ossm/ossm-remote-clip/cad/ossm-remote-clip.step", None),
    "super-ossm-blank-cover": ("just-b-nsfw__Super-OSSM/1. Super OSSM/PCB Housing/Step/Blank Cover.step", [(-100.1, -96, -20, 20, -12, 13, 200)]),
}
name = sys.argv[1]
src, regions = JOBS[name]
s = cq.importers.importStep(str(G / src)).val()
if regions is None:  # lettering modelled as separate solids standing on the body: keep the body only
    sol = sorted(s.Solids(), key=lambda x: -x.Volume())
    print(name, "volumes", [round(x.Volume(), 1) for x in sol])
    a, n = sol[0], len(sol) - 1
    s0 = s
else:
    s0 = s.Solids()[0]
    pick = []
    for f in s0.Faces():
        b = f.BoundingBox()
        if any(b.xmin >= x0 and b.xmax <= x1 and b.ymin >= y0 and b.ymax <= y1 and b.zmin >= z0 and b.zmax <= z1 and f.Area() < am
               for x0, x1, y0, y1, z0, z1, am in regions):
            pick.append(f)
    n = len(pick)
    d = BRepAlgoAPI_Defeaturing()
    d.SetShape(s0.wrapped)
    li = TopTools_ListOfShape()
    for f in pick:
        li.Append(f.wrapped)
    d.AddFacesToRemove(li)
    d.Build()
    a = cq.Shape.cast(d.Shape())
cq.exporters.export(cq.Workplane(obj=a), str(H / f"{name}.step"))
cq.exporters.export(cq.Workplane(obj=a), str(H / f"{name}.stl"), tolerance=0.02, angularTolerance=0.15)
print(f"{name}: picked {n}; valid={BRepCheck_Analyzer(a.wrapped).IsValid()} solids={len(a.Solids())} faces {len(s0.Faces())}->{len(a.Faces())} volume {s0.Volume():.0f}->{a.Volume():.0f}")
