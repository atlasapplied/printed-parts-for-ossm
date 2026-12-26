#!/usr/bin/env python3
"""Convert a STEP file to a closed STL, and refuse to write one that is not closed.

    python step_to_stl.py part.step part.stl

Why: Open CASCADE's mesher silently skips some faces (mostly the sloped faces of screw recesses), so a direct export can
have whole surfaces missing. Converting every face to a spline surface first avoids that. Gaps left at sliver faces are
closed only if the whole gap is smaller than 0.1 mm across.
Every triangle's centre is compared with the true surface; settings are tightened until none is more than 0.06 mm away. Needs CadQuery. Licence: CERN-OHL-S v2.
"""
import collections, struct, sys
import cadquery as cq, numpy as np
from OCP.BRep import BRep_Tool
from OCP.BRepBuilderAPI import BRepBuilderAPI_NurbsConvert
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRepAdaptor import BRepAdaptor_Surface
from OCP.TopAbs import TopAbs_REVERSED
from OCP.BRepTools import BRepTools
from OCP.TopLoc import TopLoc_Location
MAX_GAP = 0.1
MAX_SAG = 0.06
SETTINGS = ((0.02, 0.15), (0.01, 0.1), (0.005, 0.1), (0.02, 0.05), (0.01, 0.05), (0.005, 0.03), (0.05, 0.2))


def triangles(solid, tol, ang, nurbs=True):
    s = BRepBuilderAPI_NurbsConvert(solid.wrapped, True).Shape() if nurbs else solid.copy().wrapped
    BRepTools.Clean_s(s)
    BRepMesh_IncrementalMesh(s, tol, False, ang, True)
    V, F, sag = [], [], 0.0
    for f in cq.Shape.cast(s).Faces():
        loc = TopLoc_Location(); t = BRep_Tool.Triangulation_s(f.wrapped, loc)
        if t is None: continue
        T, o = loc.Transformation(), len(V)
        for i in range(1, t.NbNodes() + 1):
            q = t.Node(i).Transformed(T); V.append((q.X(), q.Y(), q.Z()))
        surf = BRepAdaptor_Surface(f.wrapped, False); uv = [t.UVNode(i) for i in range(1, t.NbNodes() + 1)]
        rev = f.wrapped.Orientation() == TopAbs_REVERSED
        for i in range(1, t.NbTriangles() + 1):
            a, b, c = t.Triangle(i).Get()
            q = surf.Value(sum(uv[k - 1].X() for k in (a, b, c)) / 3, sum(uv[k - 1].Y() for k in (a, b, c)) / 3)
            m = (np.array(V[o + a - 1]) + V[o + b - 1] + V[o + c - 1]) / 3; sag = max(sag, float(np.linalg.norm(m - (q.X(), q.Y(), q.Z()))))
            a, b, c = (a, c, b) if rev else (a, b, c); F.append((o + a - 1, o + b - 1, o + c - 1))
    return np.array(V), np.array(F), sag


def weld(V, F, dec):
    _, first, inv = np.unique(np.round(V, dec), axis=0, return_index=True, return_inverse=True)
    F = inv.reshape(-1)[F]; F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 2] != F[:, 0])]
    return V[first], F


def open_edges(F):
    d = collections.Counter((a, b) for t in F for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])))
    return [e for e, n in d.items() if d.get((e[1], e[0]), 0) != n]


def close_slivers(V, F):
    """Join each ring of open edges with triangles, if the ring is narrower than MAX_GAP or has no area."""
    nxt = collections.defaultdict(list)
    for a, b in open_edges(F): nxt[b].append(a)
    new = []
    while nxt:
        s = next(iter(nxt)); ring = [s]; cur = s
        while nxt.get(cur):
            cur2 = nxt[cur].pop()
            if not nxt[cur]: del nxt[cur]
            cur = cur2
            if cur == s: break
            ring.append(cur)
        if cur != s: raise ValueError("open ring that does not close")
        P = V[ring]; c = P - P.mean(0); width = np.ptp(c @ np.linalg.svd(c, full_matrices=False)[2].T, axis=0)[1]
        if width > MAX_GAP: raise ValueError(f"gap {width:.2f} mm wide")
        new += [(ring[0], ring[i], ring[i + 1]) for i in range(1, len(ring) - 1)]
        print(f"  closed a sliver: {len(ring)} points, {np.ptp(P, axis=0).max():.3f} mm long, {width:.4f} mm wide")
    return np.vstack([F, new]) if new else F


def volume(V, F):
    a, b, c = (V[F[:, i]] for i in range(3)); return float(np.einsum("ij,ij->i", a, np.cross(b, c)).sum() / 6)


def solid_mesh(s):
    why = []
    for nurbs in (True, False):
        for tol, ang in SETTINGS:
            V, F, sag = triangles(s, tol, ang, nurbs); tag = f"{'spline' if nurbs else 'plain'} {tol}/{ang}: sag {sag:.3f}"
            if sag > MAX_SAG: why.append(tag); continue
            try: V, F = weld(V, F, 5); F = close_slivers(V, F)
            except ValueError as e: why.append(f"{tag}, {e}"); continue
            if open_edges(F): why.append(f"{tag}, {len(open_edges(F))} open edges"); continue
            if volume(V, F) <= 0: why.append(f"{tag}, inside out"); continue
            print("  used", tag); return V, F
    raise SystemExit("no setting gives a closed, accurate mesh; nothing written\n  " + "\n  ".join(why))


def convert(src, out, scale=1):
    parts, total = [], 0
    for s in (x for v in cq.importers.importStep(src).vals() for x in v.Solids()):
        V, F = solid_mesh(s.scale(scale) if scale != 1 else s); parts.append(V[F]); total += volume(V, F)
    T = np.vstack(parts).astype("<f4"); n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
    rec = np.zeros(len(T), dtype=[("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]); rec["n"], rec["v"] = n, T
    with open(out, "wb") as f: f.write(b"Atlas Applied Research Ltd".ljust(80)); f.write(struct.pack("<I", len(T))); f.write(rec.tobytes())
    return total, len(T)


if __name__ == "__main__":
    print(sys.argv[1].split("/")[-1], "volume %.0f mm3, %d triangles, closed" % convert(*sys.argv[1:3]))
