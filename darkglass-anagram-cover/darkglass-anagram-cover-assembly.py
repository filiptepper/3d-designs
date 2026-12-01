"""OCP CAD Viewer assembly preview for the Darkglass Anagram cover and plexiglass frame."""

import argparse
import importlib.util
from pathlib import Path
from build123d import Align, Box, Compound, Cylinder, Pos


MAGNET_HEIGHT = 2.0


def _load_module(name: str, filename: str):
    path = Path(__file__).resolve().parent / filename
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _plexi_z_offset(frame_mod, mode: str) -> float:
    if mode == "under_mount":
        return frame_mod.MAGNET_DEPTH + frame_mod.MAGNET_TOP_SKIN
    if mode == "u_channel":
        slot_h = frame_mod.PLEXI_T + frame_mod.PLEXI_CLEARANCE
        return max(0.8, frame_mod.MAGNET_DEPTH + frame_mod.MAGNET_TOP_SKIN - slot_h)
    return 0.0


def build_assembly(mode: str | None = None):
    """Assemble the cover, magnet frame, 2mm plexiglass sheet, and magnets."""
    here = Path(__file__).resolve().parent
    cover_mod = _load_module("anagram_cover", str(here / "darkglass-anagram-cover-v2.py"))
    frame_mod = _load_module("plexi_frame", str(here / "darkglass-anagram-plexiglass-frame.py"))

    active_mode = mode or frame_mod.FRAME_MODE
    cover_part = cover_mod.cover.part
    frame_part = frame_mod.build_frame(active_mode).part

    cover_top_z = cover_mod.inner_h + cover_mod.wall
    screen_y = cover_mod.hole_y_offset

    positioned_frame = Pos(0.0, screen_y, cover_top_z) * frame_part

    plexi_w = frame_mod.PLEXI_W_BY_MODE[active_mode]
    plexi_z = cover_top_z + _plexi_z_offset(frame_mod, active_mode)
    plexi_sheet = Pos(0.0, screen_y, plexi_z) * Box(
        plexi_w,
        frame_mod.PLEXI_L,
        frame_mod.PLEXI_T,
        align=(Align.CENTER, Align.CENTER, Align.MIN),
    )

    magnet_r = frame_mod.MAGNET_DIA / 2
    frame_magnets = [
        Pos(sign * frame_mod.MAGNET_CENTER_X, screen_y, cover_top_z)
        * Cylinder(
            radius=magnet_r,
            height=MAGNET_HEIGHT,
            align=(Align.CENTER, Align.CENTER, Align.MIN),
        )
        for sign in (-1.0, 1.0)
    ]
    cover_magnets = [
        Pos(sign * cover_mod.magnet_x, screen_y, cover_top_z - cover_mod.wall)
        * Cylinder(
            radius=cover_mod.magnet_dia / 2,
            height=cover_mod.wall,
            align=(Align.CENTER, Align.CENTER, Align.MIN),
        )
        for sign in (-1.0, 1.0)
    ]
    magnets = Compound(children=frame_magnets + cover_magnets)

    return {
        "mode": active_mode,
        "plexi_w": plexi_w,
        "plexi_l": frame_mod.PLEXI_L,
        "cover": cover_part,
        "frame": positioned_frame,
        "plexiglass": plexi_sheet,
        "magnets": magnets,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--mode",
        default=None,
        help="Optional frame mode override (defaults to FRAME_MODE in darkglass-anagram-plexiglass-frame.py)",
    )
    parser.add_argument(
        "--screenshot",
        type=Path,
        default=None,
        help="Optional PNG output path to capture from OCP CAD Viewer",
    )
    args = parser.parse_args()

    asm = build_assembly(mode=args.mode)
    shapes = [asm["cover"], asm["frame"], asm["plexiglass"], asm["magnets"]]
    names = ["Cover", f"Frame_{asm['mode']}", "Plexiglass", "Magnets"]
    colors = [
        (0.22, 0.22, 0.25, 1.0),
        (0.95, 0.45, 0.10, 1.0),
        (0.15, 0.70, 0.90, 0.45),
        (0.78, 0.80, 0.84, 1.0),
    ]

    try:
        from ocp_vscode import Camera, save_screenshot, show

        show_kwargs = {"names": names, "colors": colors}
        if args.screenshot is not None:
            show_kwargs["reset_camera"] = Camera.ISO

        show(*shapes, **show_kwargs)
        if args.screenshot is not None:
            args.screenshot.parent.mkdir(parents=True, exist_ok=True)
            save_screenshot(str(args.screenshot))
            print(f"Saved screenshot: {args.screenshot}")
    except Exception as exc:
        print(f"OCP CAD Viewer not available: {exc}")


if __name__ == "__main__":
    main()
