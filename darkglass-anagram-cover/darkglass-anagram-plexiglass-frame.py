"""Parametric magnet-mounted frame for a 2.0mm Darkglass Anagram plexiglass cover."""

from pathlib import Path
from build123d import (
    Align,
    Axis,
    Box,
    BuildPart,
    BuildSketch,
    Circle,
    Locations,
    Mode,
    Rectangle,
    RectangleRounded,
    extrude,
    export_stl,
    fillet,
)

# Plexiglass panel dimensions (mm)
PLEXI_T = 2.0
PLEXI_L = 41.0
PLEXI_CLEARANCE = 0.25  # room for fitment + glue/thin tape

# Width by mode (all clear the 177mm screen cutout and align magnets at X = +/-97mm)
PLEXI_W_BY_MODE = {
    "end_caps": 180.0,     # sits recessed flush between magnet caps
    "u_channel": 186.0,    # slides 4mm deep into side U-channel caps
    "under_mount": 204.0,  # full-width seamless top over under-mounted magnet pads
    "perimeter": 180.0,    # sits recessed inside 4-sided rabbet frame
}

# Magnet pocket parameters (mm) — aligned with darkglass-anagram-cover-v2.py (X = +/-97.0)
MAGNET_DIA = 5.0
MAGNET_CLEARANCE = 0.25  # 5.25mm drop-in fit for glue or tape
MAGNET_DEPTH = 2.1       # 2.0mm magnet + 0.1mm adhesive allowance (blind pocket)
MAGNET_CENTER_X = 97.0
MAGNET_TOP_SKIN = 0.6    # solid plastic above magnet (blind pocket)

# Frame style: "end_caps" | "u_channel" | "under_mount" | "perimeter"
FRAME_MODE = "u_channel"
GLUE_OVERLAP = 4.0      # overlap onto plexiglass ends (mm)
OUTER_MARGIN_X = 2.5    # plastic margin outside magnet hole (mm)
PERIMETER_RAIL_Y = 3.0  # top/bottom rail width when FRAME_MODE == "perimeter"
STEP_LIP_T = 0.8        # wall/lip thickness above/below plexiglass (mm)
CORNER_R = 2.0


def _round_outer_z_edges(part: BuildPart, outer_half_x: float, radius: float) -> None:
    outer_edges = [
        e for e in part.edges().filter_by(Axis.Z)
        if abs(abs(e.center().X) - outer_half_x) < 0.1
    ]
    if outer_edges:
        fillet(outer_edges, radius=radius)


def build_frame(mode: str = FRAME_MODE) -> BuildPart:
    """Build a 2mm-plexiglass magnet frame in the requested style."""
    plexi_w = PLEXI_W_BY_MODE[mode]
    outer_half_x = MAGNET_CENTER_X + (MAGNET_DIA / 2) + OUTER_MARGIN_X
    outer_w = outer_half_x * 2
    magnet_r = (MAGNET_DIA + MAGNET_CLEARANCE) / 2

    if mode == "perimeter":
        frame_h = max(PLEXI_T + STEP_LIP_T, MAGNET_DEPTH + MAGNET_TOP_SKIN)
        outer_l = PLEXI_L + 2 * PERIMETER_RAIL_Y
        window_w = plexi_w - 2 * GLUE_OVERLAP
        window_l = PLEXI_L - 2 * GLUE_OVERLAP

        with BuildPart() as part:
            with BuildSketch():
                RectangleRounded(outer_w, outer_l, CORNER_R)
            extrude(amount=frame_h)

            with BuildSketch():
                Rectangle(window_w, window_l)
            extrude(amount=frame_h, mode=Mode.SUBTRACT)

            with BuildSketch():
                Rectangle(plexi_w + 2 * PLEXI_CLEARANCE, PLEXI_L + 2 * PLEXI_CLEARANCE)
            extrude(amount=PLEXI_T, mode=Mode.SUBTRACT)

            with BuildSketch():
                with Locations([(-MAGNET_CENTER_X, 0.0), (MAGNET_CENTER_X, 0.0)]):
                    Circle(radius=magnet_r)
            extrude(amount=MAGNET_DEPTH, mode=Mode.SUBTRACT)
        return part

    if mode == "under_mount":
        # Full-width plexiglass sits on top of two magnet pads (Z = pad_h .. pad_h + PLEXI_T)
        pad_h = MAGNET_DEPTH + MAGNET_TOP_SKIN
        lip_w = 0.8
        lip_h = 1.4
        pad_inner_x = 90.0  # clears 177mm screen cutout (88.5mm) with 1.5mm margin
        pad_outer_x = outer_half_x + lip_w
        pad_w = pad_outer_x - pad_inner_x
        pad_cx = (pad_inner_x + pad_outer_x) / 2
        lip_cx = outer_half_x + lip_w / 2

        with BuildPart() as part:
            for sign in (-1.0, 1.0):
                with Locations((sign * pad_cx, 0.0, 0.0)):
                    Box(pad_w, PLEXI_L, pad_h, align=(Align.CENTER, Align.CENTER, Align.MIN))
                # Outer alignment lip so 204x43mm plexiglass registers flush
                with Locations((sign * lip_cx, 0.0, pad_h)):
                    Box(lip_w, PLEXI_L, lip_h, align=(Align.CENTER, Align.CENTER, Align.MIN))

            _round_outer_z_edges(part, pad_outer_x, CORNER_R)

            with BuildSketch():
                with Locations([(-MAGNET_CENTER_X, 0.0), (MAGNET_CENTER_X, 0.0)]):
                    Circle(radius=magnet_r)
            extrude(amount=MAGNET_DEPTH, mode=Mode.SUBTRACT)
        return part

    if mode == "u_channel":
        # Two side end-caps with a 2.2mm-tall horizontal U-slot for 2.0mm plexiglass
        slot_h = PLEXI_T + PLEXI_CLEARANCE
        bottom_wall = max(0.8, MAGNET_DEPTH + MAGNET_TOP_SKIN - slot_h)
        cap_h = max(bottom_wall + slot_h + STEP_LIP_T, MAGNET_DEPTH + MAGNET_TOP_SKIN)
        slot_z = bottom_wall
        inner_x = (plexi_w / 2) - GLUE_OVERLAP          # 93 - 4 = 89.0mm
        slot_end_x = (plexi_w / 2) + PLEXI_CLEARANCE    # 93.2mm (leaves 1.3mm before magnet)
        cap_w = outer_half_x - inner_x
        cap_cx = (inner_x + outer_half_x) / 2
        slot_w = slot_end_x - inner_x
        slot_cx = (inner_x + slot_end_x) / 2

        with BuildPart() as part:
            for sign in (-1.0, 1.0):
                with Locations((sign * cap_cx, 0.0, 0.0)):
                    Box(cap_w, PLEXI_L, cap_h, align=(Align.CENTER, Align.CENTER, Align.MIN))
            _round_outer_z_edges(part, outer_half_x, CORNER_R)

            for sign in (-1.0, 1.0):
                with Locations((sign * slot_cx, 0.0, slot_z)):
                    Box(
                        slot_w,
                        PLEXI_L + 1.0,
                        slot_h,
                        align=(Align.CENTER, Align.CENTER, Align.MIN),
                        mode=Mode.SUBTRACT,
                    )

            with BuildSketch():
                with Locations([(-MAGNET_CENTER_X, 0.0), (MAGNET_CENTER_X, 0.0)]):
                    Circle(radius=magnet_r)
            extrude(amount=MAGNET_DEPTH, mode=Mode.SUBTRACT)
        return part

    # "end_caps" — stepped flush end-caps covering only the magnet ends
    frame_h = max(PLEXI_T + STEP_LIP_T, MAGNET_DEPTH + MAGNET_TOP_SKIN)
    inner_x = (plexi_w / 2) - GLUE_OVERLAP
    cap_w = outer_half_x - inner_x
    cap_cx = (inner_x + outer_half_x) / 2
    recess_inner_x = (plexi_w / 2) + PLEXI_CLEARANCE
    recess_w = recess_inner_x - inner_x
    recess_cx = (inner_x + recess_inner_x) / 2

    with BuildPart() as part:
        for sign in (-1.0, 1.0):
            with Locations((sign * cap_cx, 0.0, 0.0)):
                Box(cap_w, PLEXI_L, frame_h, align=(Align.CENTER, Align.CENTER, Align.MIN))
        _round_outer_z_edges(part, outer_half_x, CORNER_R)

        with BuildSketch():
            with Locations([(-recess_cx, 0.0), (recess_cx, 0.0)]):
                Rectangle(recess_w, PLEXI_L + 1.0)
        extrude(amount=PLEXI_T, mode=Mode.SUBTRACT)

        with BuildSketch():
            with Locations([(-MAGNET_CENTER_X, 0.0), (MAGNET_CENTER_X, 0.0)]):
                Circle(radius=magnet_r)
        extrude(amount=MAGNET_DEPTH, mode=Mode.SUBTRACT)

    return part


if __name__ == "__main__":
    builds_dir = Path(__file__).resolve().parent.parent / "builds"
    builds_dir.mkdir(parents=True, exist_ok=True)
    out_path = builds_dir / f"darkglass_anagram_plexiglass_frame_{FRAME_MODE}.stl"

    frame = build_frame(FRAME_MODE)
    export_stl(frame.part, str(out_path))
    bb = frame.part.bounding_box()
    print(f"Exported {out_path}")
    print(f"Plexi: {PLEXI_W_BY_MODE[FRAME_MODE]:.1f} x {PLEXI_L:.1f} x {PLEXI_T:.1f}mm")
    print(f"Frame Size: X={bb.size.X:.2f}mm, Y={bb.size.Y:.2f}mm, Z={bb.size.Z:.2f}mm")

    try:
        from ocp_vscode import show

        show(frame.part, names=[f"plexiglass_frame_{FRAME_MODE}"])
    except Exception as exc:
        print(f"OCP CAD Viewer not available: {exc}")
