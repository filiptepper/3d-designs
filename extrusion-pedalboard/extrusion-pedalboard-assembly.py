"""Complete assembly builder, clearance verifier, and OCP CAD Viewer preview for the LINK-400 pedalboard."""

import argparse
import importlib.util
import math
from pathlib import Path
from typing import Dict, List
import build123d as bd

# ==============================================================================
# SHARED PLATFORM GEOMETRY & 2020 EXTRUSION SPECIFICATIONS
# ==============================================================================

EXTRUSION_PROFILE = 20.0       # 2020 extrusion width and height (mm)
EXTRUSION_LENGTH = 400.0       # Extrusion span socket-to-socket (mm)
DECK_ANGLE_DEG = 10.0          # Deck incline angle (degrees)
DECK_ANGLE_RAD = math.radians(DECK_ANGLE_DEG)

# Elevation parameters (+12.0 mm along Z, preserving the 80.0 deg stance line):
# dY = -12.0 * tan(10 deg) = -2.1159 mm.
ELEVATION_Z = 12.0
ELEVATION_Y = -ELEVATION_Z * math.tan(DECK_ANGLE_RAD)

# Elevated 2020 extrusion centers in local (Y, Z) coordinates:
RAIL_CENTERS_YZ = [
    (round(14.17 + ELEVATION_Y, 2), round(21.87 + ELEVATION_Z, 2)),   # Rail 1 (Front):     (12.05, 33.87)
    (round(63.41 + ELEVATION_Y, 2), round(30.56 + ELEVATION_Z, 2)),   # Rail 2 (Mid-Front): (61.29, 42.56)
    (round(112.65 + ELEVATION_Y, 2), round(39.24 + ELEVATION_Z, 2)),  # Rail 3 (Mid-Rear):  (110.53, 51.24)
    (round(161.89 + ELEVATION_Y, 2), round(47.92 + ELEVATION_Z, 2)),  # Rail 4 (Rear):      (159.77, 59.92)
]

# Coordinate spacing along X:
X_SOCKET_L = 6.35
X_SOCKET_R = 406.35
X_RAIL_CENTER = (X_SOCKET_L + X_SOCKET_R) / 2.0  # 206.35 mm
X_MID_PLANE = X_RAIL_CENTER


def build_2020_rail(
    length: float = EXTRUSION_LENGTH,
    slotted: bool = True,
) -> bd.Solid:
    """Generate a single 2020 aluminum extrusion along the X axis."""
    with bd.BuildPart() as bp:
        bd.Box(
            length,
            EXTRUSION_PROFILE,
            EXTRUSION_PROFILE,
            align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.CENTER),
        )

        if slotted:
            with bd.BuildPart(mode=bd.Mode.SUBTRACT):
                bd.Cylinder(radius=2.5, height=length + 2.0, rotation=(0, 90, 0))
                for angle in (0, 90, 180, 270):
                    with bd.Locations(bd.Rotation(angle, 0, 0)):
                        with bd.Locations((0.0, 0.0, 10.0 - 1.0)):
                            bd.Box(length + 2.0, 6.2, 2.2)
                        with bd.Locations((0.0, 0.0, 10.0 - 3.5)):
                            bd.Box(length + 2.0, 9.2, 3.5)

    return bp.part


def build_all_extrusions(
    length: float = EXTRUSION_LENGTH,
    slotted: bool = True,
) -> List[bd.Solid]:
    """Build the 4x 2020 aluminum extrusions seated inside the elevated leg sockets."""
    base_rail = build_2020_rail(length=length, slotted=slotted)
    return [
        bd.Pos(X_RAIL_CENTER, cy, cz) * bd.Rotation(DECK_ANGLE_DEG, 0, 0) * base_rail
        for cy, cz in RAIL_CENTERS_YZ
    ]


def _load_module(name: str, filename: str):
    path = Path(__file__).resolve().parent / filename
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _place_slider_on_rail_top(
    slider: bd.Solid,
    rail_index: int,
    x_pos: float,
    plate_t: float,
    flip_u: bool = False,
) -> bd.Solid:
    """Mount a T-slot slider into the top slot of the given 2020 rail."""
    cy, cz = RAIL_CENTERS_YZ[rail_index]
    z_rot = -90.0 if flip_u else 90.0
    local_slider = (
        bd.Pos(0.0, 0.0, 10.0 + plate_t)
        * bd.Rotation(0.0, 0.0, z_rot)
        * bd.Rotation(180.0, 0.0, 0.0)
        * slider
    )
    return bd.Pos(x_pos, cy, cz) * bd.Rotation(DECK_ANGLE_DEG, 0.0, 0.0) * local_slider


def build_complete_assembly() -> Dict[str, object]:
    """Build legs, 2020 rails, and T-slot sliders in assembled positions."""
    legs_mod = _load_module("extrusion_pedalboard_legs", "extrusion-pedalboard-legs.py")
    slider_bot_mod = _load_module("extrusion_pedalboard_slider_bottom", "extrusion-pedalboard-slider-bottom.py")
    slider_top_mod = _load_module("extrusion_pedalboard_slider_top", "extrusion-pedalboard-slider-top.py")

    leg_l = legs_mod.build_elevated_leg(is_left=True, through_hole_logo=True)
    leg_r = legs_mod.build_elevated_leg(is_left=False, through_hole_logo=True)
    rails = build_all_extrusions(length=EXTRUSION_LENGTH, slotted=True)

    slider_bot_raw = slider_bot_mod.build_slider().part
    slider_top_raw = slider_top_mod.build_slider().part
    sliders_bottom = bd.Compound(
        children=[
            _place_slider_on_rail_top(
                slider_bot_raw,
                rail_index=0,
                x_pos=sx,
                plate_t=slider_bot_mod.PLATE_T,
                flip_u=False,
            )
            for sx in (128.0, 288.0)
        ]
    )
    sliders_top = bd.Compound(
        children=[
            _place_slider_on_rail_top(
                slider_top_raw,
                rail_index=3,
                x_pos=sx,
                plate_t=slider_top_mod.PLATE_T,
                flip_u=True,
            )
            for sx in (128.0, 288.0)
        ]
    )

    return {
        "modules": {
            "legs": legs_mod,
            "slider_bottom": slider_bot_mod,
            "slider_top": slider_top_mod,
        },
        "leg_left_elevated": leg_l,
        "leg_right_elevated": leg_r,
        "rail_1_front": rails[0],
        "rail_2_mid_front": rails[1],
        "rail_3_mid_rear": rails[2],
        "rail_4_rear": rails[3],
        "sliders_bottom": sliders_bottom,
        "sliders_top": sliders_top,
        "raw_slider_bottom": slider_bot_raw,
        "raw_slider_top": slider_top_raw,
    }


def analyze_clearances() -> Dict[str, float]:
    """Compute and print vertical rail elevations above the floor (Z = 0)."""
    cos_t = math.cos(DECK_ANGLE_RAD)
    sin_t = math.sin(DECK_ANGLE_RAD)

    results: Dict[str, float] = {}
    print("=" * 72)
    print("ELEVATED PLATFORM CLEARANCE ANALYSIS (+12mm Lift, Z = 0 is floor):")
    print("=" * 72)

    for i, (cy, cz) in enumerate(RAIL_CENTERS_YZ, start=1):
        z_front = cz - 10.0 * sin_t - 10.0 * cos_t
        z_rear = cz + 10.0 * sin_t - 10.0 * cos_t
        results[f"rail_{i}_bottom_min_z"] = min(z_front, z_rear)
        print(f"Rail {i}: Center=({cy:.2f}, {cz:.2f}) mm | Bottom Face Z = [{z_front:.2f}, {z_rear:.2f}] mm")

    print("=" * 72)
    return results


def export_all(asm: Dict[str, object]) -> None:
    """Export printable leg and slider STLs plus assembled reference STL to builds/."""
    legs_mod = asm["modules"]["legs"]
    builds_dir = Path(__file__).resolve().parent.parent / "builds"
    builds_dir.mkdir(parents=True, exist_ok=True)
    print("\nExporting 3D Printable STLs to builds/...")

    bd.export_stl(
        legs_mod.orient_leg_flat(asm["leg_left_elevated"], True),
        str(builds_dir / "pedalboard_leg_elevated_l.stl"),
        tolerance=0.04,
        angular_tolerance=0.08,
    )
    print("  [OK] builds/pedalboard_leg_elevated_l.stl")

    bd.export_stl(
        legs_mod.orient_leg_flat(asm["leg_right_elevated"], False),
        str(builds_dir / "pedalboard_leg_elevated_r.stl"),
        tolerance=0.04,
        angular_tolerance=0.08,
    )
    print("  [OK] builds/pedalboard_leg_elevated_r.stl")

    bd.export_stl(
        asm["raw_slider_bottom"],
        str(builds_dir / "slider_2020_T-slot6_typeB_27x50.stl"),
    )
    print("  [OK] builds/slider_2020_T-slot6_typeB_27x50.stl")

    bd.export_stl(
        asm["raw_slider_top"],
        str(builds_dir / "pedalboard_slider_top_37x50.stl"),
    )
    print("  [OK] builds/pedalboard_slider_top_37x50.stl")

    rails_solid = (
        asm["rail_1_front"]
        + asm["rail_2_mid_front"]
        + asm["rail_3_mid_rear"]
        + asm["rail_4_rear"]
    )
    full_assembly = asm["leg_left_elevated"] + asm["leg_right_elevated"] + rails_solid
    bd.export_stl(
        full_assembly,
        str(builds_dir / "pedalboard_extrusion_assembly_v2.stl"),
        tolerance=0.05,
        angular_tolerance=0.1,
    )
    print("  [OK] builds/pedalboard_extrusion_assembly_v2.stl")


def _render_fallback_screenshot(shapes: list, colors: list, out_path: Path) -> None:
    """Render transparent RGBA assembly screenshot matching docs/screenshot-guide.md."""
    import tempfile
    import vtk

    ren = vtk.vtkRenderer()
    ren.SetBackground(0.0, 0.0, 0.0)
    ren.SetBackgroundAlpha(0.0)

    with tempfile.TemporaryDirectory() as tmp:
        for idx, (shape, rgba) in enumerate(zip(shapes, colors)):
            stl_path = Path(tmp) / f"part_{idx}.stl"
            bd.export_stl(shape, str(stl_path), tolerance=0.05, angular_tolerance=0.1)
            reader = vtk.vtkSTLReader()
            reader.SetFileName(str(stl_path))
            reader.Update()
            mapper = vtk.vtkPolyDataMapper()
            mapper.SetInputConnection(reader.GetOutputPort())
            mapper.SetResolveCoincidentTopologyToPolygonOffset()
            actor = vtk.vtkActor()
            actor.SetMapper(mapper)
            actor.GetProperty().SetColor(*rgba[:3])
            actor.GetProperty().SetAmbient(0.55)
            actor.GetProperty().SetDiffuse(0.45)
            actor.GetProperty().SetSpecular(0.08)
            ren.AddActor(actor)

    cam = ren.GetActiveCamera()
    cam.ParallelProjectionOn()
    cam.SetFocalPoint(X_RAIL_CENTER, 90.0, 40.0)
    cam.SetPosition(X_RAIL_CENTER + 300.0, -240.0, 260.0)
    cam.SetViewUp(0.0, 0.0, 1.0)
    ren.ResetCamera()
    cam.Zoom(0.85)
    ren.ResetCameraClippingRange()

    win = vtk.vtkRenderWindow()
    win.SetOffScreenRendering(1)
    win.SetAlphaBitPlanes(1)
    win.AddRenderer(ren)
    win.SetSize(2626, 1352)
    win.SetMultiSamples(4)
    win.Render()

    w2i = vtk.vtkWindowToImageFilter()
    w2i.SetInput(win)
    w2i.SetInputBufferTypeToRGBA()
    w2i.Update()

    out_path.parent.mkdir(parents=True, exist_ok=True)
    writer = vtk.vtkPNGWriter()
    writer.SetFileName(str(out_path))
    writer.SetInputConnection(w2i.GetOutputPort())
    writer.Write()


def show_assembly(asm: Dict[str, object], screenshot: Path | None = None) -> None:
    """Broadcast the assembly to OCP CAD Viewer and optionally save a screenshot."""
    rails_solid = (
        asm["rail_1_front"]
        + asm["rail_2_mid_front"]
        + asm["rail_3_mid_rear"]
        + asm["rail_4_rear"]
    )
    shapes = [
        asm["leg_left_elevated"],
        asm["leg_right_elevated"],
        rails_solid,
        asm["sliders_bottom"],
        asm["sliders_top"],
    ]
    names = [
        "Left Leg (+12mm, Logo Cutout)",
        "Right Leg (+12mm, Logo Cutout)",
        "4x 2020 Aluminum Rails",
        "Bottom Sliders (27x50mm)",
        "Top Asymmetric Sliders (37x50mm)",
    ]
    colors = [
        (0.22, 0.22, 0.25, 1.0),
        (0.22, 0.22, 0.25, 1.0),
        (0.75, 0.76, 0.78, 1.0),
        (0.95, 0.75, 0.15, 1.0),
        (0.85, 0.25, 0.55, 1.0),
    ]

    saved = False
    try:
        from ocp_vscode import Camera, save_screenshot, show

        show_kwargs = {"names": names, "colors": colors}
        if screenshot is not None:
            show_kwargs["reset_camera"] = Camera.ISO
            if screenshot.exists():
                screenshot.unlink()

        show(*shapes, **show_kwargs)
        if screenshot is not None:
            screenshot.parent.mkdir(parents=True, exist_ok=True)
            save_screenshot(str(screenshot.resolve()), port=3939)
            saved = screenshot.exists() and screenshot.stat().st_size > 0
            if saved:
                print(f"Saved screenshot: {screenshot}")
    except Exception as exc:
        print(f"OCP CAD Viewer not available: {exc}")

    if screenshot is not None and not saved:
        _render_fallback_screenshot(shapes, colors, screenshot)
        print(f"Saved fallback screenshot: {screenshot}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--export",
        action="store_true",
        help="Export printable leg/slider STLs and assembly STL into builds/",
    )
    parser.add_argument(
        "--screenshot",
        type=Path,
        default=None,
        help="Optional PNG output path to capture from OCP CAD Viewer",
    )
    args = parser.parse_args()

    asm = build_complete_assembly()
    print("\nComponent Summary:")
    for key in (
        "leg_left_elevated",
        "leg_right_elevated",
        "rail_1_front",
        "rail_2_mid_front",
        "rail_3_mid_rear",
        "rail_4_rear",
        "sliders_bottom",
        "sliders_top",
    ):
        part = asm[key]
        bb = part.bounding_box()
        print(f"  {key:<22} | Valid: {part.is_valid!s:<5} | Volume: {part.volume / 1000.0:>6.2f} cm^3 | BBox: {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f} mm")

    analyze_clearances()
    if args.export:
        export_all(asm)
    show_assembly(asm, screenshot=args.screenshot)


if __name__ == "__main__":
    main()
