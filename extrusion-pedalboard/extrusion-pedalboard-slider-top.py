"""2020 T-slot (6mm, Type B) asymmetric top slider with a 37mm x 50mm plate (10mm / 27mm)."""

from pathlib import Path
from build123d import (
    Axis,
    BuildLine,
    BuildPart,
    BuildSketch,
    Locations,
    Plane,
    Polyline,
    RectangleRounded,
    export_stl,
    extrude,
    fillet,
    make_face,
)

# Original T-slot 6 Type B tongue dimensions (mm)
NECK_HALF_W = 2.95       # 5.90 mm total neck width
NECK_H = 2.20            # 2.20 mm neck height
HEAD_HALF_W = 5.75       # 11.50 mm total T-head width
HEAD_TOP_HALF_W = 3.25   # 6.50 mm top width after 2.50 mm 45-deg chamfers
HEAD_H = 2.50            # 2.50 mm head height

# Asymmetric plate dimensions (mm): 10mm flush side + 27mm extended side = 37mm total
PLATE_FLUSH_W = 10.0     # flush with 2020 extrusion edge on -X side
PLATE_EXTENDED_W = 43.0  # 17 mm overhang past 2020 extrusion edge on +X side
PLATE_W = PLATE_FLUSH_W + PLATE_EXTENDED_W
PLATE_CENTER_X = (PLATE_EXTENDED_W - PLATE_FLUSH_W) / 2.0
PLATE_T = 3.00
PLATE_CORNER_R = 2.0     # rounded corner radius (mm)
PLATE_EDGE_R = 0.0       # rounded plate surface edge radius (mm)
LENGTH = 70.0            # 50.00 mm extrusion length


def build_slider() -> BuildPart:
    """Build the 2020 T-slot 6 Type B slider with an asymmetric 37mm x 50mm plate."""
    tongue_pts = [
        (-NECK_HALF_W, PLATE_T),
        (-NECK_HALF_W, PLATE_T + NECK_H),
        (-HEAD_HALF_W, PLATE_T + NECK_H),
        (-HEAD_TOP_HALF_W, PLATE_T + NECK_H + HEAD_H),
        (HEAD_TOP_HALF_W, PLATE_T + NECK_H + HEAD_H),
        (HEAD_HALF_W, PLATE_T + NECK_H),
        (NECK_HALF_W, PLATE_T + NECK_H),
        (NECK_HALF_W, PLATE_T),
        (-NECK_HALF_W, PLATE_T),
    ]

    with BuildPart() as part:
        with BuildSketch():
            with Locations((PLATE_CENTER_X, 0.0)):
                RectangleRounded(PLATE_W, LENGTH, PLATE_CORNER_R)
        extrude(amount=PLATE_T)
        bottom_face = part.faces().sort_by(Axis.Z)[0]
        if PLATE_EDGE_R > 0:
            fillet(bottom_face.edges(), radius=PLATE_EDGE_R)

        with BuildSketch(Plane.XZ):
            with BuildLine():
                Polyline(*tongue_pts)
            make_face()
        extrude(amount=LENGTH / 2.0, both=True)
    return part


if __name__ == "__main__":
    out_dir = Path(__file__).resolve().parent.parent / "builds"
    out_dir.mkdir(exist_ok=True)
    out_path = out_dir / "extrusion-pedalboard-slider-bottom.stl"

    slider = build_slider()
    export_stl(slider.part, str(out_path))
    bb = slider.part.bounding_box()
    print(f"Exported {out_path}")
    print(f"Size: X={bb.size.X:.2f}mm, Y={bb.size.Y:.2f}mm, Z={bb.size.Z:.2f}mm")

    try:
        from ocp_vscode import show

        show(slider.part, names=["pedalboard_slider_top"])
    except Exception as exc:
        print(f"OCP CAD Viewer not available: {exc}")
