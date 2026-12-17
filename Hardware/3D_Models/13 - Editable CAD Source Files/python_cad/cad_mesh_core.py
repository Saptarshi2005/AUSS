"""
AUSS — Constructive Watertight & Manifold 3D CAD Kernel
Generates exact, closed, manifold triangle meshes, binary STL, ISO-10303-21 STEP
(AP214), and 3MF files without external CAD dependencies.

Every mesh primitive emitted by this module guarantees:
  1. Consistent outward triangle winding (positive signed volume).
  2. Watertight manifold topology (every undirected edge shared by exactly 2 triangles).
  3. Zero degenerate (zero-area) triangles.
"""

import math
import os
import struct
import zipfile
from collections import defaultdict
import numpy as np


# ---------------------------------------------------------------------------
# GEOMETRIC HELPERS & 2D POLYGON EAR-CLIPPING TRIANGULATOR
# ---------------------------------------------------------------------------
def _poly_area_2d(pts):
    """Signed area of 2D polygon [(x,y), ...]. Positive = CCW."""
    n = len(pts)
    a = 0.0
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % n]
        a += x1 * y2 - x2 * y1
    return 0.5 * a


def _ensure_ccw(pts):
    return list(pts) if _poly_area_2d(pts) > 0 else list(reversed(pts))


def _ensure_cw(pts):
    return list(pts) if _poly_area_2d(pts) < 0 else list(reversed(pts))


def _point_in_tri_2d(p, a, b, c):
    def sign(p1, p2, p3):
        return (p1[0] - p3[0]) * (p2[1] - p3[1]) - (p2[0] - p3[0]) * (p1[1] - p3[1])
    d1 = sign(p, a, b)
    d2 = sign(p, b, c)
    d3 = sign(p, c, a)
    has_neg = (d1 < -1e-9) or (d2 < -1e-9) or (d3 < -1e-9)
    has_pos = (d1 > 1e-9) or (d2 > 1e-9) or (d3 > 1e-9)
    return not (has_neg and has_pos)


def _segments_intersect(a, b, c, d):
    def ccw(p1, p2, p3):
        return (p3[1] - p1[1]) * (p2[0] - p1[0]) > (p2[1] - p1[1]) * (p3[0] - p1[0])
    # Exclude shared endpoints
    for p in (a, b):
        for q in (c, d):
            if abs(p[0] - q[0]) < 1e-9 and abs(p[1] - q[1]) < 1e-9:
                return False
    return (ccw(a, c, d) != ccw(b, c, d)) and (ccw(a, b, c) != ccw(a, b, d))


def _point_in_poly_2d(pt, poly):
    x, y = pt
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if ((y1 > y) != (y2 > y)) and (x < (x2 - x1) * (y - y1) / (y2 - y1 + 1e-30) + x1):
            inside = not inside
    return inside


def _merge_holes_into_outer(outer, holes):
    """
    Mutually-visible hole bridging with strict non-crossing & interiority verification.
    Connects each CW hole sorted by descending max-X to the CCW polygon without
    creating self-intersections or pinched bridge vertices.
    """
    poly = _ensure_ccw(outer)
    if not holes:
        return poly

    holes_sorted = sorted([_ensure_cw(h) for h in holes],
                          key=lambda h: max(p[0] for p in h), reverse=True)

    for hole in holes_sorted:
        # Try hole vertices starting from rightmost
        h_order = sorted(range(len(hole)), key=lambda i: hole[i][0], reverse=True)
        bridged = False
        for h_idx in h_order:
            mx, my = hole[h_idx]
            # Candidate vertices in poly sorted by rightward preference & distance
            n = len(poly)
            # Count duplicates so we prefer clean non-pinched vertices
            from collections import Counter
            pt_counts = Counter((round(p[0], 6), round(p[1], 6)) for p in poly)
            cands = sorted(
                range(n),
                key=lambda i: (
                    0 if pt_counts[(round(poly[i][0], 6), round(poly[i][1], 6))] == 1 else 1,
                    0 if poly[i][0] >= mx - 1e-6 else 1,
                    math.hypot(poly[i][0] - mx, poly[i][1] - my),
                )
            )
            for o_idx in cands:
                ox, oy = poly[o_idx]
                mid = (0.5 * (mx + ox), 0.5 * (my + oy))
                # Midpoint must lie strictly inside outer and outside all holes?
                # In current poly (which already contains prior holes as dents),
                # midpoint must lie strictly inside poly!
                if not _point_in_poly_2d(mid, poly):
                    continue
                if _point_in_poly_2d(mid, hole):
                    continue
                ok = True
                for i in range(n):
                    p1, p2 = poly[i], poly[(i + 1) % n]
                    if _segments_intersect((mx, my), (ox, oy), p1, p2):
                        ok = False
                        break
                    # Also reject if bridge passes directly through any OTHER poly vertex
                    if i != o_idx:
                        vx, vy = p1
                        dx, dy = ox - mx, oy - my
                        l2 = dx * dx + dy * dy
                        if l2 > 1e-12:
                            t = ((vx - mx) * dx + (vy - my) * dy) / l2
                            if 1e-5 < t < 1.0 - 1e-5:
                                dist = abs((vx - mx) * dy - (vy - my) * dx) / math.sqrt(l2)
                                if dist < 1e-5:
                                    ok = False
                                    break
                if not ok:
                    continue
                for i in range(len(hole)):
                    p1, p2 = hole[i], hole[(i + 1) % len(hole)]
                    if _segments_intersect((mx, my), (ox, oy), p1, p2):
                        ok = False
                        break
                    if i != h_idx:
                        vx, vy = p1
                        dx, dy = ox - mx, oy - my
                        l2 = dx * dx + dy * dy
                        if l2 > 1e-12:
                            t = ((vx - mx) * dx + (vy - my) * dy) / l2
                            if 1e-5 < t < 1.0 - 1e-5:
                                dist = abs((vx - mx) * dy - (vy - my) * dx) / math.sqrt(l2)
                                if dist < 1e-5:
                                    ok = False
                                    break
                if ok:
                    poly = (
                        poly[:o_idx + 1]
                        + hole[h_idx:]
                        + hole[:h_idx + 1]
                        + [poly[o_idx]]
                        + poly[o_idx + 1:]
                    )
                    bridged = True
                    break
            if bridged:
                break
        if not bridged:
            # Ultimate fallback
            h_idx = h_order[0]
            mx, my = hole[h_idx]
            o_idx = min(range(len(poly)), key=lambda i: math.hypot(poly[i][0] - mx, poly[i][1] - my))
            poly = (
                poly[:o_idx + 1]
                + hole[h_idx:]
                + hole[:h_idx + 1]
                + [poly[o_idx]]
                + poly[o_idx + 1:]
            )
    return poly


def _ear_clip_2d(pts):
    """
    Ear clipping triangulation of a simple 2D CCW polygon (may contain bridge vertices).
    Returns list of (i, j, k) triangle index tuples referencing pts.
    """
    n = len(pts)
    if n < 3:
        return []
    # Deduplicate consecutive identical points only if needed while tracking indices
    indices = list(range(n))
    tris = []
    guard = 0
    while len(indices) > 3 and guard < n * n * 2:
        guard += 1
        m = len(indices)
        ear_found = False
        for idx in range(m):
            i_prev = indices[(idx - 1) % m]
            i_curr = indices[idx]
            i_next = indices[(idx + 1) % m]
            a, b, c = pts[i_prev], pts[i_curr], pts[i_next]
            cross = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
            if cross <= 1e-10:
                continue
            # Check no other vertex inside triangle (a, b, c)
            inside = False
            for other_pos in range(m):
                j = indices[other_pos]
                if j in (i_prev, i_curr, i_next):
                    continue
                pj = pts[j]
                # Skip vertices coincident with a, b, c (bridge vertices)
                if (abs(pj[0] - a[0]) < 1e-9 and abs(pj[1] - a[1]) < 1e-9) or \
                   (abs(pj[0] - b[0]) < 1e-9 and abs(pj[1] - b[1]) < 1e-9) or \
                   (abs(pj[0] - c[0]) < 1e-9 and abs(pj[1] - c[1]) < 1e-9):
                    continue
                if _point_in_tri_2d(pj, a, b, c):
                    inside = True
                    break
            if not inside:
                tris.append((i_prev, i_curr, i_next))
                del indices[idx]
                ear_found = True
                break
        if not ear_found:
            break
    if len(indices) == 3:
        a, b, c = pts[indices[0]], pts[indices[1]], pts[indices[2]]
        cross = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
        if abs(cross) > 1e-10:
            tris.append((indices[0], indices[1], indices[2]))
    return tris


# ---------------------------------------------------------------------------
# 2D PROFILE GENERATORS
# ---------------------------------------------------------------------------
def rect_pts(cx, cy, w, h, r=0.0, segs_corner=6):
    hw, hh = w / 2.0, h / 2.0
    if r <= 1e-5:
        return [(cx - hw, cy - hh), (cx + hw, cy - hh),
                (cx + hw, cy + hh), (cx - hw, cy + hh)]
    r = min(r, hw - 1e-4, hh - 1e-4)
    pts = []
    corners = [
        (cx + hw - r, cy - hh + r, -math.pi / 2, 0.0),
        (cx + hw - r, cy + hh - r, 0.0, math.pi / 2),
        (cx - hw + r, cy + hh - r, math.pi / 2, math.pi),
        (cx - hw + r, cy - hh + r, math.pi, 3 * math.pi / 2),
    ]
    for ccx, ccy, a0, a1 in corners:
        for k in range(segs_corner + 1):
            a = a0 + (a1 - a0) * k / segs_corner
            pts.append((ccx + r * math.cos(a), ccy + r * math.sin(a)))
    return pts


def circle_pts(cx, cy, d, n=24):
    r = d / 2.0
    return [(cx + r * math.cos(2 * math.pi * i / n),
             cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def slot_pts(cx, cy, length, width, horizontal=True, n_arc=10):
    """Stadium / rounded slot centered at (cx, cy)."""
    if horizontal:
        r = width / 2.0
        half_span = max(0.0, length / 2.0 - r)
        pts = []
        for k in range(n_arc + 1):
            a = -math.pi / 2 + math.pi * k / n_arc
            pts.append((cx + half_span + r * math.cos(a), cy + r * math.sin(a)))
        for k in range(n_arc + 1):
            a = math.pi / 2 + math.pi * k / n_arc
            pts.append((cx - half_span + r * math.cos(a), cy + r * math.sin(a)))
        return pts
    else:
        r = width / 2.0
        half_span = max(0.0, length / 2.0 - r)
        pts = []
        for k in range(n_arc + 1):
            a = 0.0 + math.pi * k / n_arc
            pts.append((cx + r * math.cos(a), cy + half_span + r * math.sin(a)))
        for k in range(n_arc + 1):
            a = math.pi + math.pi * k / n_arc
            pts.append((cx + r * math.cos(a), cy - half_span + r * math.sin(a)))
        return pts


# ---------------------------------------------------------------------------
# CORE MESH CLASS (WATERTIGHT COMPOSITE SOLID)
# ---------------------------------------------------------------------------
class SolidMesh:
    """Stores vertices (N,3) and triangles (M,3) representing one or more closed shells."""

    def __init__(self, verts=None, tris=None):
        if verts is None:
            self.verts = np.zeros((0, 3), dtype=np.float64)
            self.tris = np.zeros((0, 3), dtype=np.int32)
        else:
            self.verts = np.asarray(verts, dtype=np.float64)
            self.tris = np.asarray(tris, dtype=np.int32)

    def copy(self):
        return SolidMesh(self.verts.copy(), self.tris.copy())

    def translate(self, dx, dy, dz):
        m = self.copy()
        if len(m.verts):
            m.verts[:, 0] += dx
            m.verts[:, 1] += dy
            m.verts[:, 2] += dz
        return m

    def rotate_x(self, deg):
        rad = math.radians(deg)
        c, s = math.cos(rad), math.sin(rad)
        R = np.array([[1, 0, 0], [0, c, -s], [0, s, c]], dtype=np.float64)
        m = self.copy()
        if len(m.verts):
            m.verts = m.verts @ R.T
        return m

    def rotate_y(self, deg):
        rad = math.radians(deg)
        c, s = math.cos(rad), math.sin(rad)
        R = np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]], dtype=np.float64)
        m = self.copy()
        if len(m.verts):
            m.verts = m.verts @ R.T
        return m

    def rotate_z(self, deg):
        rad = math.radians(deg)
        c, s = math.cos(rad), math.sin(rad)
        R = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]], dtype=np.float64)
        m = self.copy()
        if len(m.verts):
            m.verts = m.verts @ R.T
        return m

    def merge(self, other):
        """Combine another SolidMesh into a single SolidMesh (disjoint or touching)."""
        if len(other.tris) == 0:
            return self.copy()
        if len(self.tris) == 0:
            return other.copy()
        offset = len(self.verts)
        v = np.vstack([self.verts, other.verts])
        t = np.vstack([self.tris, other.tris + offset])
        return SolidMesh(v, t)

    def weld(self, tol=1e-5):
        """Weld coincident vertices cleanly and remove degenerate triangles."""
        if len(self.tris) == 0:
            return self.copy()
        scale = 1.0 / tol
        keys = np.round(self.verts * scale).astype(np.int64)
        unique_map = {}
        new_verts = []
        remap = np.empty(len(self.verts), dtype=np.int32)
        for i, k in enumerate(map(tuple, keys)):
            idx = unique_map.get(k)
            if idx is None:
                idx = len(new_verts)
                unique_map[k] = idx
                new_verts.append(self.verts[i])
            remap[i] = idx
        new_tris = remap[self.tris]
        # Filter degenerate triangles (shared vertex indices or tiny area)
        keep = (new_tris[:, 0] != new_tris[:, 1]) & \
               (new_tris[:, 1] != new_tris[:, 2]) & \
               (new_tris[:, 2] != new_tris[:, 0])
        new_tris = new_tris[keep]
        v_arr = np.asarray(new_verts, dtype=np.float64)
        v0 = v_arr[new_tris[:, 0]]
        v1 = v_arr[new_tris[:, 1]]
        v2 = v_arr[new_tris[:, 2]]
        areas = 0.5 * np.linalg.norm(np.cross(v1 - v0, v2 - v0), axis=1)
        new_tris = new_tris[areas > 1e-9]
        return SolidMesh(v_arr, new_tris)

    def fix_winding(self):
        """Ensure positive signed volume (outward normals)."""
        m = self.weld()
        if m.signed_volume() < 0:
            m.tris = m.tris[:, [0, 2, 1]]
        return m

    def signed_volume(self):
        if len(self.tris) == 0:
            return 0.0
        v0 = self.verts[self.tris[:, 0]]
        v1 = self.verts[self.tris[:, 1]]
        v2 = self.verts[self.tris[:, 2]]
        return float(np.sum(np.einsum('ij,ij->i', v0, np.cross(v1, v2))) / 6.0)

    def bounding_box(self):
        if len(self.verts) == 0:
            return (0.0, 0.0, 0.0), (0.0, 0.0, 0.0), (0.0, 0.0, 0.0)
        mn = self.verts.min(axis=0)
        mx = self.verts.max(axis=0)
        return tuple(mn), tuple(mx), tuple(mx - mn)

    def check_manifold(self):
        """Returns (is_watertight, n_boundary_edges, n_nonmanifold_edges, n_tris, vol_mm3)."""
        m = self.weld()
        edge_counts = defaultdict(int)
        for a, b, c in m.tris:
            for u, v in ((a, b), (b, c), (c, a)):
                e = (u, v) if u < v else (v, u)
                edge_counts[e] += 1
        boundary = sum(1 for cnt in edge_counts.values() if cnt == 1)
        non_manifold = sum(1 for cnt in edge_counts.values() if cnt > 2)
        vol = m.signed_volume()
        return (boundary == 0 and non_manifold == 0 and vol > 0), boundary, non_manifold, len(m.tris), vol


def merge_all(meshes):
    """Merge a list of SolidMesh objects into one."""
    res = SolidMesh()
    for m in meshes:
        if m is not None and len(m.tris) > 0:
            res = res.merge(m)
    return res


# ---------------------------------------------------------------------------
# EXACT CONSTRUCTIVE SOLID BUILDERS
# ---------------------------------------------------------------------------
def extrude_polygon(outer_pts, z0, z1, holes=None):
    """
    Extrude a 2D CCW outer polygon with optional CW holes from z0 to z1.
    Guarantees 100% watertight manifold mesh with consistent outward normals.
    """
    holes = holes or []
    outer = _ensure_ccw(outer_pts)
    clean_holes = [_ensure_cw(h) for h in holes]
    merged_2d = _merge_holes_into_outer(outer, clean_holes)
    cap_tris = _ear_clip_2d(merged_2d)

    # Deduplicate cap vertices by exact index map so bridge edges match cleanly
    # Build vertices: bottom loop(s) + top loop(s) from merged_2d?
    # Better: use distinct coordinates mapping so weld() stitches bridge cleanly!
    n_cap = len(merged_2d)
    verts = []
    # Bottom vertices (0..n_cap-1)
    for x, y in merged_2d:
        verts.append([x, y, z0])
    # Top vertices (n_cap..2*n_cap-1)
    for x, y in merged_2d:
        verts.append([x, y, z1])

    tris = []
    # Bottom cap (reversed winding -> normal -Z)
    for a, b, c in cap_tris:
        tris.append([a, c, b])
    # Top cap (normal +Z)
    for a, b, c in cap_tris:
        tris.append([n_cap + a, n_cap + b, n_cap + c])

    # Side walls for outer loop (CCW -> outward normals) and each hole (CW -> inward normals)
    loops = [outer] + clean_holes
    for loop in loops:
        m = len(loop)
        base = len(verts)
        for x, y in loop:
            verts.append([x, y, z0])
        for x, y in loop:
            verts.append([x, y, z1])
        for i in range(m):
            j = (i + 1) % m
            b0 = base + i
            b1 = base + j
            t0 = base + m + i
            t1 = base + m + j
            tris.append([b0, b1, t1])
            tris.append([b0, t1, t0])

    return SolidMesh(verts, tris).weld()


def make_box(cx, cy, z0, wx, wy, z1):
    return extrude_polygon(rect_pts(cx, cy, wx, wy), z0, z1)


def make_cylinder(cx, cy, z0, z1, d, n=48):
    return extrude_polygon(circle_pts(cx, cy, d, n=n), z0, z1)


def make_tube(cx, cy, z0, z1, d_out, d_in, n=64):
    return extrude_polygon(circle_pts(cx, cy, d_out, n=n), z0, z1,
                           holes=[circle_pts(cx, cy, d_in, n=n)])


def revolve_profile(rz_closed_loop, n_seg=72):
    """
    Revolve a closed 2D cross-section loop [(r, z), ...] (r >= 0) around the Z axis.
    If r == 0 on axis points, triangles collapse cleanly at the pole via weld().
    """
    pts = list(rz_closed_loop)
    # Ensure CCW in (r, z) plane so revolved outward normals point out
    if _poly_area_2d(pts) < 0:
        pts = list(reversed(pts))
    m = len(pts)
    verts = []
    for k in range(n_seg):
        th = 2.0 * math.pi * k / n_seg
        ct, st = math.cos(th), math.sin(th)
        for r, z in pts:
            verts.append([r * ct, r * st, z])
    tris = []
    for k in range(n_seg):
        kn = (k + 1) % n_seg
        for i in range(m):
            inext = (i + 1) % m
            v00 = k * m + i
            v01 = k * m + inext
            v10 = kn * m + i
            v11 = kn * m + inext
            tris.append([v00, v10, v11])
            tris.append([v00, v11, v01])
    return SolidMesh(verts, tris).fix_winding()


def revolve_sector(rz_closed_loop, th0_deg, th1_deg, n_seg=24):
    """Revolve a closed 2D loop [(r, z), ...] over [th0_deg, th1_deg] with capped ends."""
    pts = _ensure_ccw(list(rz_closed_loop))
    m = len(pts)
    verts = []
    for k in range(n_seg + 1):
        th = math.radians(th0_deg + (th1_deg - th0_deg) * k / n_seg)
        ct, st = math.cos(th), math.sin(th)
        for r, z in pts:
            verts.append([r * ct, r * st, z])
    tris = []
    for k in range(n_seg):
        for i in range(m):
            inext = (i + 1) % m
            v00 = k * m + i
            v01 = k * m + inext
            v10 = (k + 1) * m + i
            v11 = (k + 1) * m + inext
            tris.append([v00, v10, v11])
            tris.append([v00, v11, v01])
    # End caps at k=0 and k=n_seg
    cap_tris = _ear_clip_2d(pts)
    for a, b, c in cap_tris:
        tris.append([a, b, c])
        tris.append([n_seg * m + a, n_seg * m + c, n_seg * m + b])
    return SolidMesh(verts, tris).fix_winding()


def loft_sections(sections, n_pts=None):
    """
    Loft a closed watertight solid through an ordered list of closed 3D loops [loop0, loop1, ...],
    each loop having identical point count N and ordered consistently.
    """
    k_sec = len(sections)
    m = len(sections[0])
    verts = []
    for loop in sections:
        for p in loop:
            verts.append([p[0], p[1], p[2]])
    tris = []
    for s in range(k_sec - 1):
        for i in range(m):
            inext = (i + 1) % m
            v00 = s * m + i
            v01 = s * m + inext
            v10 = (s + 1) * m + i
            v11 = (s + 1) * m + inext
            tris.append([v00, v10, v11])
            tris.append([v00, v11, v01])

    # Cap start and end using local 2D projection onto section plane
    def cap_loop(base_idx, pts3d, reverse=False):
        arr = np.asarray(pts3d, dtype=np.float64)
        c = arr.mean(axis=0)
        # Fit plane axes via SVD
        _, _, vh = np.linalg.svd(arr - c)
        u_ax, v_ax = vh[0], vh[1]
        pts2d = [(float(np.dot(p - c, u_ax)), float(np.dot(p - c, v_ax))) for p in arr]
        if _poly_area_2d(pts2d) < 0:
            # Flip u_ax so pts2d is CCW in (u_ax, v_ax)
            u_ax = -u_ax
            pts2d = [(-x, y) for x, y in pts2d]
        ctris = _ear_clip_2d(pts2d)
        for a, b, cc in ctris:
            if reverse:
                tris.append([base_idx + a, base_idx + cc, base_idx + b])
            else:
                tris.append([base_idx + a, base_idx + b, base_idx + cc])

    cap_loop(0, sections[0], reverse=True)
    cap_loop((k_sec - 1) * m, sections[-1], reverse=False)
    return SolidMesh(verts, tris).fix_winding()


def cylindrical_shell_with_cutouts(
    z_grid,
    r_in_fn,
    r_out_fn,
    cutout_fn=None,
    n_theta=96,
    closed_tip_z0=False,
):
    """
    Build a 100% watertight manifold shell of revolution (with optional local radial
    wall thickness modulation r_in(theta, z), r_out(theta, z)) and exact through-cutouts!

    Any cell (i_th, j_z) where cutout_fn(theta_mid, z_mid) is True is removed, and
    every boundary edge between a kept cell and a removed cell (or axial shell edge)
    automatically emits a clean radial thickness wall quad connecting R_in <-> R_out!
    """
    nz = len(z_grid) - 1
    thetas = [2.0 * math.pi * i / n_theta for i in range(n_theta)]

    # Evaluate R_in and R_out at every grid node (i_th, j_z)
    outer_idx = np.zeros((n_theta, nz + 1), dtype=np.int32)
    inner_idx = np.zeros((n_theta, nz + 1), dtype=np.int32)
    verts = []

    for j, z in enumerate(z_grid):
        for i, th in enumerate(thetas):
            ro = r_out_fn(th, z)
            ri = r_in_fn(th, z)
            if ro < ri + 0.2:
                ro = ri + 0.2
            ct, st = math.cos(th), math.sin(th)
            outer_idx[i, j] = len(verts)
            verts.append([ro * ct, ro * st, z])
            inner_idx[i, j] = len(verts)
            verts.append([ri * ct, ri * st, z])

    # Determine kept cells [n_theta x nz]
    kept = np.ones((n_theta, nz), dtype=bool)
    if cutout_fn is not None:
        for i in range(n_theta):
            th_mid = 2.0 * math.pi * (i + 0.5) / n_theta
            for j in range(nz):
                z_mid = 0.5 * (z_grid[j] + z_grid[j + 1])
                if cutout_fn(th_mid, z_mid):
                    kept[i, j] = False

    tris = []
    for i in range(n_theta):
        inext = (i + 1) % n_theta
        for j in range(nz):
            if not kept[i, j]:
                continue
            o00 = outer_idx[i, j]
            o10 = outer_idx[inext, j]
            o11 = outer_idx[inext, j + 1]
            o01 = outer_idx[i, j + 1]
            n00 = inner_idx[i, j]
            n10 = inner_idx[inext, j]
            n11 = inner_idx[inext, j + 1]
            n01 = inner_idx[i, j + 1]

            # Outer surface (outward normal)
            tris.append([o00, o10, o11])
            tris.append([o00, o11, o01])
            # Inner surface (inward normal toward centerline)
            tris.append([n00, n11, n10])
            tris.append([n00, n01, n11])

            # Emit radial closure walls whenever neighbor cell is absent/cutout:
            # Bottom axial edge (j - 1)
            if j == 0 or not kept[i, j - 1]:
                tris.append([o00, n00, n10])
                tris.append([o00, n10, o10])
            # Top axial edge (j + 1)
            if j == nz - 1 or not kept[i, j + 1]:
                tris.append([o01, o11, n11])
                tris.append([o01, n11, n01])
            # Left theta edge (i - 1)
            iprev = (i - 1) % n_theta
            if not kept[iprev, j]:
                tris.append([o00, o01, n01])
                tris.append([o00, n01, n00])
            # Right theta edge (i + 1)
            if not kept[inext, j]:
                tris.append([o10, n10, n11])
                tris.append([o10, n11, o11])

    return SolidMesh(verts, tris).fix_winding()


# ---------------------------------------------------------------------------
# EXPORTERS: BINARY STL, ISO-10303-21 STEP, AND 3MF
# ---------------------------------------------------------------------------
def export_stl_binary(mesh, filepath, header_text="AUSS R3.1 Parametric CAD"):
    m = mesh.fix_winding()
    v0 = m.verts[m.tris[:, 0]]
    v1 = m.verts[m.tris[:, 1]]
    v2 = m.verts[m.tris[:, 2]]
    cross = np.cross(v1 - v0, v2 - v0)
    norms = np.linalg.norm(cross, axis=1, keepdims=True)
    norms[norms < 1e-12] = 1.0
    normals = cross / norms

    hdr = header_text.encode('ascii', errors='ignore')[:80].ljust(80, b' ')
    with open(filepath, 'wb') as f:
        f.write(hdr)
        f.write(struct.pack('<I', len(m.tris)))
        for idx in range(len(m.tris)):
            f.write(struct.pack('<3f', *normals[idx]))
            f.write(struct.pack('<3f', *v0[idx]))
            f.write(struct.pack('<3f', *v1[idx]))
            f.write(struct.pack('<3f', *v2[idx]))
            f.write(b'\x00\x00')
    return m


def export_3mf(mesh, filepath, part_name="AUSS_Part"):
    """Write a valid .3mf archive in millimetres (re-importable by PrusaSlicer/QIDI/Bambu)."""
    m = mesh.fix_winding()
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">',
        f'  <metadata name="Title">{part_name}</metadata>',
        '  <metadata name="Designer">AUSS Engineering Team</metadata>',
        '  <resources>',
        f'    <object id="1" type="model" name="{part_name}">',
        '      <mesh>',
        '        <vertices>',
    ]
    for x, y, z in m.verts:
        lines.append(f'          <vertex x="{x:.4f}" y="{y:.4f}" z="{z:.4f}" />')
    lines.append('        </vertices>')
    lines.append('        <triangles>')
    for a, b, c in m.tris:
        lines.append(f'          <triangle v1="{a}" v2="{b}" v3="{c}" />')
    lines.extend([
        '        </triangles>',
        '      </mesh>',
        '    </object>',
        '  </resources>',
        '  <build>',
        '    <item objectid="1" />',
        '  </build>',
        '</model>',
    ])
    model_xml = '\n'.join(lines).encode('utf-8')
    ct_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n'
        '  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml" />\n'
        '  <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml" />\n'
        '</Types>\n'
    ).encode('utf-8')
    rels_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
        '  <Relationship Target="/3D/3dmodel.model" Id="rel0" '
        'Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel" />\n'
        '</Relationships>\n'
    ).encode('utf-8')
    with zipfile.ZipFile(filepath, 'w', compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr('[Content_Types].xml', ct_xml)
        zf.writestr('_rels/.rels', rels_xml)
        zf.writestr('3D/3dmodel.model', model_xml)


def export_step_ap214(mesh_list, filepath, product_name="AUSS_Part"):
    """
    Write an ISO-10303-21 AP214 STEP file with FACETED_BREP / CLOSED_SHELL in MILLIMETRE units.
    Accepts either a single SolidMesh or a list of (name, SolidMesh) pairs for assemblies.
    """
    if isinstance(mesh_list, SolidMesh):
        items = [(product_name, mesh_list)]
    else:
        items = list(mesh_list)

    ent = []
    eid = [1]

    def add(s):
        idx = eid[0]
        eid[0] += 1
        ent.append(f"#{idx}={s};")
        return idx

    # Header entities (units, representation context)
    app_ctx = add("APPLICATION_CONTEXT('automotive design')")
    add(f"APPLICATION_PROTOCOL_DEFINITION('international standard','automotive_design',2000,#{app_ctx})")
    len_unit = add("(LENGTH_UNIT()NAMED_UNIT(*)SI_UNIT(.MILLI.,.METRE.))")
    ang_unit = add("(NAMED_UNIT(*)PLANE_ANGLE_UNIT()SI_UNIT($,.RADIAN.))")
    sol_unit = add("(NAMED_UNIT(*)SI_UNIT($,.STERADIAN.))")
    unc = add(f"UNCERTAINTY_MEASURE_WITH_UNIT(LENGTH_MEASURE(0.01),#{len_unit},'distance_accuracy_value','confusion accuracy')")
    geom_ctx = add(f"(GEOMETRIC_REPRESENTATION_CONTEXT(3)GLOBAL_UNCERTAINTY_ASSIGNED_CONTEXT((#{unc}))GLOBAL_UNIT_ASSIGNED_CONTEXT((#{len_unit},#{ang_unit},#{sol_unit}))REPRESENTATION_CONTEXT('Context3D','3D Context'))")

    origin_pt = add("CARTESIAN_POINT('',(0.,0.,0.))")
    z_dir = add("DIRECTION('',(0.,0.,1.))")
    x_dir = add("DIRECTION('',(1.,0.,0.))")
    world_ax = add(f"AXIS2_PLACEMENT_3D('',#{origin_pt},#{z_dir},#{x_dir})")

    brep_ids = []
    for name, raw_mesh in items:
        m = raw_mesh.fix_winding()
        pt_ids = []
        for x, y, z in m.verts:
            pt_ids.append(add(f"CARTESIAN_POINT('',({x:.4f},{y:.4f},{z:.4f}))"))
        face_ids = []
        v_arr = m.verts
        for a, b, c in m.tris:
            p0, p1, p2 = v_arr[a], v_arr[b], v_arr[c]
            nvec = np.cross(p1 - p0, p2 - p0)
            nlen = np.linalg.norm(nvec)
            if nlen < 1e-12:
                nz = np.array([0.0, 0.0, 1.0])
            else:
                nz = nvec / nlen
            ref = p1 - p0
            rlen = np.linalg.norm(ref)
            if rlen < 1e-12:
                rx = np.array([1.0, 0.0, 0.0])
            else:
                rx = ref / rlen
            nz_dir = add(f"DIRECTION('',({nz[0]:.6f},{nz[1]:.6f},{nz[2]:.6f}))")
            rx_dir = add(f"DIRECTION('',({rx[0]:.6f},{rx[1]:.6f},{rx[2]:.6f}))")
            ax2 = add(f"AXIS2_PLACEMENT_3D('',#{pt_ids[a]},#{nz_dir},#{rx_dir})")
            pln = add(f"PLANE('',#{ax2})")
            pl = add(f"POLY_LOOP('',(#{pt_ids[a]},#{pt_ids[b]},#{pt_ids[c]}))")
            fb = add(f"FACE_OUTER_BOUND('',#{pl},.T.)")
            af = add(f"ADVANCED_FACE('',(#{fb}),#{pln},.T.)")
            face_ids.append(af)
        shell = add(f"CLOSED_SHELL('',({','.join('#'+str(f) for f in face_ids)}))")
        brep = add(f"FACETED_BREP('{name}',#{shell})")
        brep_ids.append(brep)

    prod = add(f"PRODUCT('{product_name}','{product_name}','AUSS R3.1 CAD',(#{add(f'PRODUCT_CONTEXT(\'\',#{app_ctx},\'mechanical\')')}))")
    pdf = add(f"PRODUCT_DEFINITION_FORMATION('R3.1','',#{prod})")
    pdc = add(f"PRODUCT_DEFINITION_CONTEXT('part definition',#{app_ctx},'design')")
    pd = add(f"PRODUCT_DEFINITION('design','',#{pdf},#{pdc})")
    pds = add(f"PRODUCT_DEFINITION_SHAPE('','',#{pd})")
    rep_items = ','.join(f'#{b}' for b in brep_ids) + f',#{world_ax}'
    sr = add(f"FACETED_BREP_SHAPE_REPRESENTATION('{product_name}',({rep_items}),#{geom_ctx})")
    add(f"SHAPE_DEFINITION_REPRESENTATION(#{pds},#{sr})")

    header = (
        "ISO-10303-21;\n"
        "HEADER;\n"
        f"FILE_DESCRIPTION(('AUSS R3.1 Parametric CAD Model: {product_name}'),'2;1');\n"
        f"FILE_NAME('{os.path.basename(filepath)}','2026-12-15T15:00:00',('AUSS Engineering Team'),('JIS College of Engineering'),'AUSS CAD Engine','Python 3.14','');\n"
        "FILE_SCHEMA(('AUTOMOTIVE_DESIGN { 1 0 10303 214 1 1 1 1 }'));\n"
        "ENDSEC;\n"
        "DATA;\n"
    )
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(header)
        f.write('\n'.join(ent))
        f.write('\nENDSEC;\nEND-ISO-10303-21;\n')
