"""Elevated 2020 extrusion pedalboard side cheeks (left and right legs) with custom emblem."""

import importlib.util
from pathlib import Path
from typing import List, Optional, Tuple
import build123d as bd


def _load_rails():
    path = Path(__file__).resolve().parent / "extrusion-pedalboard-assembly.py"
    spec = importlib.util.spec_from_file_location("extrusion_pedalboard_assembly", str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_rails = _load_rails()
DECK_ANGLE_DEG = _rails.DECK_ANGLE_DEG
ELEVATION_Y = _rails.ELEVATION_Y
ELEVATION_Z = _rails.ELEVATION_Z
RAIL_CENTERS_YZ = _rails.RAIL_CENTERS_YZ
X_MID_PLANE = _rails.X_MID_PLANE
X_SOCKET_L = _rails.X_SOCKET_L

# Leg socket & cheek dimensions (mm)
SOCKET_CROSS_SECTION = 20.50   # 20.5 x 20.5 mm with clearance tolerance
SOCKET_DEPTH = 12.70           # 12.7 mm (1/2") pocket depth
BOLT_HOLE_DIA = 6.50           # dia 6.5 mm through-hole for M5/M6 bolts
CHEEK_WALL_T = 19.05           # 3/4" (19.05 mm) solid cheek thickness
RIM_LIP_T = 2.50               # 2.5 mm outer border rim protrusion

# Pre-extracted standard 2D cheek boundary loops (Y, Z)
BASE_OUTER_LOOP = [
    (174.745, 64.445), (175.681, 63.387), (176.44, 62.196), (177.003, 60.901),
    (177.356, 59.534), (185.991, 10.563), (186.127, 9.143), (186.037, 7.719),
    (185.722, 6.328), (185.192, 5.003), (184.459, 3.779), (183.542, 2.687),
    (182.464, 1.753), (181.252, 1.0), (179.936, 0.449), (178.55, 0.113),
    (177.128, -0.0), (132.049, -0.0), (131.125, 0.048), (130.213, 0.189),
    (129.32, 0.424), (128.453, 0.75), (127.624, 1.163), (126.842, 1.66),
    (126.115, 2.234), (125.451, 2.88), (123.888, 4.458), (122.248, 5.906),
    (120.531, 7.224), (118.737, 8.412), (116.866, 9.469), (114.918, 10.396),
    (112.893, 11.193), (110.791, 11.859), (108.612, 12.395), (106.356, 12.801),
    (104.023, 13.076), (101.613, 13.221), (99.126, 13.236), (96.562, 13.12),
    (93.921, 12.874), (91.203, 12.498), (88.361, 11.955), (85.652, 11.4),
    (83.078, 10.834), (80.637, 10.257), (78.331, 9.668), (76.158, 9.068),
    (74.12, 8.457), (72.215, 7.834), (70.444, 7.2), (68.808, 6.554),
    (67.305, 5.897), (65.936, 5.228), (64.701, 4.549), (63.6, 3.857),
    (62.633, 3.155), (61.8, 2.441), (61.155, 1.889), (60.461, 1.402),
    (59.726, 0.982), (58.952, 0.632), (58.148, 0.357), (57.325, 0.16),
    (56.486, 0.04), (55.638, -0.0), (7.552, -0.0), (6.161, 0.108),
    (4.804, 0.43), (3.513, 0.957), (2.318, 1.678), (1.25, 2.575),
    (0.333, 3.626), (-0.411, 4.806), (-0.963, 6.086), (-1.311, 7.437),
    (-4.833, 27.409), (-4.968, 28.815), (-4.882, 30.224), (-4.576, 31.603),
    (-4.059, 32.917), (-3.342, 34.134), (-2.444, 35.224), (-1.386, 36.16),
    (-0.195, 36.918), (1.1, 37.481), (2.467, 37.835), (166.93, 66.834),
    (168.336, 66.97), (169.746, 66.883), (171.125, 66.578), (172.439, 66.06),
    (173.655, 65.343),
]

BASE_RIM_LOOP = [
    (10.489, 7.5), (54.309, 7.5), (55.178, 7.576), (56.02, 7.802),
    (56.811, 8.171), (57.525, 8.671), (58.904, 9.737), (60.368, 10.704),
    (61.919, 11.592), (63.558, 12.422), (65.118, 13.136), (66.759, 13.82),
    (68.485, 14.477), (70.298, 15.109), (72.2, 15.719), (74.195, 16.311),
    (76.284, 16.886), (78.47, 17.447), (81.113, 18.079), (83.888, 18.693),
    (86.797, 19.291), (89.841, 19.873), (89.929, 19.89), (90.017, 19.904),
    (92.823, 20.297), (95.584, 20.569), (98.301, 20.717), (100.972, 20.738),
    (103.462, 20.639), (105.911, 20.42), (108.317, 20.08), (110.675, 19.617),
    (112.982, 19.03), (115.234, 18.317), (117.429, 17.477), (119.563, 16.509),
    (120.993, 15.768), (122.388, 14.967), (123.748, 14.108), (125.073, 13.192),
    (126.36, 12.22), (127.61, 11.193), (128.821, 10.112), (129.992, 8.978),
    (130.751, 8.351), (131.618, 7.884), (132.561, 7.597), (133.541, 7.5),
    (172.957, 7.5), (174.039, 7.619), (175.07, 7.968), (176.001, 8.533),
    (176.787, 9.286), (177.392, 10.191), (177.787, 11.206), (177.952, 12.282),
    (177.881, 13.368), (170.578, 54.785), (170.262, 55.859), (169.714, 56.835),
    (168.963, 57.665), (168.045, 58.308), (167.008, 58.73), (165.903, 58.91),
    (164.786, 58.841), (7.217, 31.057), (6.143, 30.74), (5.166, 30.192),
    (4.336, 29.441), (3.694, 28.524), (3.272, 27.487), (3.091, 26.382),
    (3.161, 25.265), (5.565, 11.632), (5.834, 10.673), (6.289, 9.787),
    (6.909, 9.009), (7.672, 8.369), (8.547, 7.893), (9.498, 7.599),
]


def make_logo_sketch(width: float = 25.0, stencil: bool = True, mirrored: bool = False) -> bd.Sketch:
    """
    Construct a 2D vector sketch of the custom geometric logo on a 425 x 680 grid.
    When stencil=True, top/bottom horizontal bars are omitted so through-cutouts
    leave no floating islands.
    """
    height = width * (680.0 / 425.0)

    if stencil:
        rects = [
            (9, 677, 116, 201),
            (9, 677, 343, 428),
            (9, 456, 230, 315),
            (485, 570, 3, 315),
            (343, 400, 230, 428),
        ]
    else:
        rects = [
            (3, 683, 116, 201),
            (3, 683, 343, 428),
            (3, 456, 230, 315),
            (485, 570, 3, 315),
            (343, 400, 230, 428),
            (3, 9, 116, 428),
            (677, 683, 116, 428),
        ]

    with bd.BuildSketch() as bs:
        for r0, r1, c0, c1 in rects:
            x0 = (c0 - 3.0) / 425.0 * width - width / 2.0
            x1 = (c1 - 3.0) / 425.0 * width - width / 2.0
            y0 = (1.0 - (r1 - 3.0) / 680.0) * height - height / 2.0
            y1 = (1.0 - (r0 - 3.0) / 680.0) * height - height / 2.0
            rw = x1 - x0
            rh = y1 - y0
            cx = (x0 + x1) / 2.0
            cy = (y0 + y1) / 2.0
            if mirrored:
                cx = -cx
            with bd.Locations((cx, cy)):
                bd.Rectangle(rw, rh, mode=bd.Mode.ADD)

    return bs.sketch


def _get_base_loops() -> Tuple[List[Tuple[float, float]], List[Tuple[float, float]]]:
    """Apply the +12.0 mm vertical elevation along the 80.0 deg stance line."""
    def _elevate(loop):
        elevated = []
        for y, z in loop:
            if z <= 0.05:
                elevated.append((y, 0.0))
            elif 55.0 <= y <= 132.0 and z <= 13.5:
                elevated.append((y, z))
            elif z >= 25.0:
                elevated.append((round(y + ELEVATION_Y, 3), round(z + ELEVATION_Z, 3)))
            else:
                factor = z / 25.0
                elevated.append((round(y + factor * ELEVATION_Y, 3), round(z + factor * ELEVATION_Z, 3)))
        return elevated

    return _elevate(BASE_OUTER_LOOP), _elevate(BASE_RIM_LOOP)


def build_elevated_leg(
    is_left: bool = True,
    through_hole_logo: bool = True,
    deboss_logo: bool = False,
    mirror_logo: Optional[bool] = None,
) -> bd.Solid:
    """Construct the elevated 2020 extrusion pedalboard leg cheek."""
    if mirror_logo is None:
        mirror_logo = is_left

    elev_outer, elev_rim = _get_base_loops()

    with bd.BuildPart() as bp:
        # 1. Main solid body: X = 0.0 .. 19.05 mm
        with bd.BuildSketch(bd.Plane.YZ):
            with bd.BuildLine():
                bd.Polyline([bd.Vector(p[0], p[1]) for p in elev_outer], close=True)
            bd.make_face()
        bd.extrude(amount=CHEEK_WALL_T)

        # 2. Outer border rim: X = -2.5 .. 0.0 mm
        with bd.BuildSketch(bd.Plane.YZ):
            with bd.BuildLine():
                bd.Polyline([bd.Vector(p[0], p[1]) for p in elev_outer], close=True)
            bd.make_face()
            with bd.BuildLine(mode=bd.Mode.SUBTRACT):
                bd.Polyline([bd.Vector(p[0], p[1]) for p in elev_rim], close=True)
            bd.make_face(mode=bd.Mode.SUBTRACT)
        with bd.Locations((-RIM_LIP_T, 0, 0)):
            bd.extrude(amount=RIM_LIP_T)

        with bd.BuildPart(mode=bd.Mode.SUBTRACT):
            # 3. 4x Extrusion sockets & 4x dia 6.5 mm bolt through-holes
            for cy, cz in RAIL_CENTERS_YZ:
                with bd.Locations((X_SOCKET_L + SOCKET_DEPTH / 2.0, cy, cz)):
                    with bd.Locations(bd.Rotation(DECK_ANGLE_DEG, 0, 0)):
                        bd.Box(SOCKET_DEPTH + 2.0, SOCKET_CROSS_SECTION, SOCKET_CROSS_SECTION)

                with bd.Locations((-RIM_LIP_T - 1.0, cy, cz)):
                    bd.Cylinder(
                        radius=BOLT_HOLE_DIA / 2.0,
                        height=X_SOCKET_L + RIM_LIP_T + 2.0,
                        rotation=(0, 90, 0),
                        align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN),
                    )

            # 4. Custom logo cutout or deboss
            if through_hole_logo:
                logo_sk = make_logo_sketch(width=25.0, stencil=True, mirrored=mirror_logo)
                with bd.BuildSketch(bd.Plane.YZ):
                    with bd.Locations((148.0, 24.5)):
                        bd.insert(logo_sk)
                with bd.Locations((-RIM_LIP_T - 2.0, 0, 0)):
                    bd.extrude(amount=CHEEK_WALL_T + RIM_LIP_T + 4.0)
            elif deboss_logo:
                logo_sk = make_logo_sketch(width=25.0, stencil=False, mirrored=mirror_logo)
                with bd.BuildSketch(bd.Plane.YZ):
                    with bd.Locations((148.0, 24.5)):
                        bd.insert(logo_sk)
                with bd.Locations((-0.2, 0, 0)):
                    bd.extrude(amount=1.4)

    leg_l = bp.part
    if is_left:
        return leg_l

    mid_plane = bd.Plane(origin=(X_MID_PLANE, 0, 0), z_dir=(1, 0, 0))
    return bd.mirror(leg_l, about=mid_plane)


def orient_leg_flat(leg: bd.Solid, is_left: bool) -> bd.Solid:
    """Rotate a leg cheek flat onto its inner socket face at Z = 0 for support-free printing."""
    rot = bd.Rotation(0, 90 if is_left else -90, 0) * leg
    bb = rot.bounding_box()
    return bd.Pos(0, 0, -bb.min.Z) * rot


def main() -> None:
    leg_l = build_elevated_leg(is_left=True, through_hole_logo=True)
    leg_r = build_elevated_leg(is_left=False, through_hole_logo=True)

    builds_dir = Path(__file__).resolve().parent.parent / "builds"
    builds_dir.mkdir(parents=True, exist_ok=True)
    bd.export_stl(orient_leg_flat(leg_l, True), str(builds_dir / "pedalboard_leg_elevated_l.stl"), tolerance=0.04, angular_tolerance=0.08)
    bd.export_stl(orient_leg_flat(leg_r, False), str(builds_dir / "pedalboard_leg_elevated_r.stl"), tolerance=0.04, angular_tolerance=0.08)
    print("Exported builds/pedalboard_leg_elevated_l.stl and builds/pedalboard_leg_elevated_r.stl")

    try:
        from ocp_vscode import show

        show(leg_l, leg_r, names=["Left Leg", "Right Leg"])
    except Exception as exc:
        print(f"OCP CAD Viewer not available: {exc}")


if __name__ == "__main__":
    main()
