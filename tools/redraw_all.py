"""Remove OSSM / R+D branding from four OSSM parts (Atlas Applied Research Ltd, 22-Dec-2026). Licence: CERN-OHL-S v2.
Input: upstream/*.step = the four files listed in CHANGES.md, from researchanddesire/OSSM @ a4a0400.
Output: out/*.step (published here in parts/ under shorter names).
Methods:
  body cover        - 0.1 mm engraved lettering: pocket faces removed with BRepAlgoAPI_Defeaturing (pockets filled flush)
  curved front      - flush colour inlays (OSSM.TECH + R+D logo): inlay solids fused into the housing (one solid)
  PitClamp lower    - 0.5 mm raised OSSM on the jaw + engraved text on the arm side: lettering faces defeatured
  active lower      - 0.5 mm raised OSSM on the jaw: lettering faces defeatured; decorative ring inlays kept
"""
import os, sys
from OCP.STEPControl import STEPControl_Reader, STEPControl_Writer, STEPControl_AsIs
from OCP.BRepAlgoAPI import BRepAlgoAPI_Defeaturing, BRepAlgoAPI_Fuse
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.TopTools import TopTools_ListOfShape
from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
import cadquery as cq
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(n):
    r = STEPControl_Reader(); assert r.ReadFile(os.path.join(H, "upstream", n)) == 1; r.TransferRoots()
    return cq.Shape.cast(r.OneShape())
def save(shape, n):
    os.makedirs(os.path.join(H, "out"), exist_ok=True)
    w = STEPControl_Writer(); w.Transfer(shape.wrapped, STEPControl_AsIs); w.Write(os.path.join(H, "out", n))
def unify(s):
    u = ShapeUpgrade_UnifySameDomain(s.wrapped, True, True, False); u.Build(); return cq.Shape.cast(u.Shape())
def pick(solid, regions):
    out = []
    for f in solid.Faces():
        b = f.BoundingBox()
        for (x0,x1,y0,y1,z0,z1,amax,zlow) in regions:
            if b.xmin>=x0 and b.xmax<=x1 and b.ymin>=y0 and b.ymax<=y1 and b.zmin>=z0 and b.zmax<=z1 and f.Area()<amax and b.zmin<=zlow:
                out.append(f); break
    return out
def defeature(solid, faces):
    d = BRepAlgoAPI_Defeaturing(); d.SetShape(solid.wrapped)
    l = TopTools_ListOfShape(); [l.Append(f.wrapped) for f in faces]
    d.AddFacesToRemove(l); d.SetRunParallel(True); d.Build()
    res = unify(cq.Shape.cast(d.Shape()))
    if len(res.Faces()) >= len(solid.Faces()): raise SystemExit("defeature made no change")
    return res
def report(name, before, after):
    print(f"{name}: valid={BRepCheck_Analyzer(after.wrapped).IsValid()} solids={len(after.Solids())} faces {len(before.Faces())}->{len(after.Faces())} "
          f"volume {before.Volume():.1f}->{after.Volume():.1f} mm3 (diff {after.Volume()-before.Volume():+.1f})")
BIG = 1e9
# 1. body cover
c = load("actuator_body-cover.step"); s = c.Solids()[0]
f = pick(s, [(-60,60,-70,40,37.65,37.85,2000,37.75)])
print("cover faces", len(f)); a = defeature(s, f); report("body-cover", s, a); save(a, "atlas_body-cover_debranded.step")
# 2. curved front
c = load("actuator_curved-front_ossm-one-piece-front-actuator-body.step"); sol = c.Solids()
fu = BRepAlgoAPI_Fuse(); args = TopTools_ListOfShape(); args.Append(sol[0].wrapped); tools = TopTools_ListOfShape()
[tools.Append(x.wrapped) for x in sol[1:]]; fu.SetArguments(args); fu.SetTools(tools); fu.Build()
a = unify(cq.Shape.cast(fu.Shape())); report("curved-front", c, a); save(a, "atlas_curved-front_debranded.step")
# 3. PitClamp lower v1.1
c = load("stand_pitclamp-lower-v1.1.step"); s = c.Solids()[0]
f = pick(s, [(43.5,51,-25,33,7.5,20.5,100,BIG), (-9,48,53.0,53.5,11.0,16.5,100,BIG)])
print("pitclamp faces", len(f)); a = defeature(s, f); report("pitclamp-lower", s, a); save(a, "atlas_pitclamp-lower-v1.1_debranded.step")
# 4. active lower (keep inlays)
c = load("stand_lower-pivot_active-lower.step"); sol = c.Solids(); s = sol[0]
f = pick(s, [(43.5,51,-25,33,7.5,20.5,100,BIG)])
print("active faces", len(f)); a = defeature(s, f); report("active-lower body", s, a)
comp = cq.Compound.makeCompound([a.Solids()[0]] + sol[1:]); save(comp, "atlas_active-lower_debranded.step")
print("active-lower saved with", len(sol)-1, "inlay solids kept")
