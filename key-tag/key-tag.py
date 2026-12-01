import argparse
from pathlib import Path
from build123d import *
from ocp_vscode import Camera, save_screenshot, show

# Dimensions of the key tag (converted to mm)
width = 15.0      # 1 cm
length = 50.0    # 7 cm
thickness = 2.0  # 2 mm
corner_radius = 3.0  # radius for rounded corners
hole_radius = 2.0    # radius for keyring hole
hole_offset = 6.0    # offset from the top edge for the keyring hole

with BuildPart() as key_tag:
    # 1. Create the main body block
    Box(
        width, 
        length, 
        thickness, 
        align=(Align.CENTER, Align.CENTER, Align.MIN)
    )
    
    # 2. Fillet the vertical edges to round the corners
    fillet(key_tag.edges().filter_by(Axis.Z), radius=corner_radius)
    
    # 3. Add a hole for the keyring on one end
    # Center of tag is at (0, 0), so the top edge is at Y = length / 2
    with BuildSketch(key_tag.faces().sort_by(Axis.Z)[-1]) as hole_sketch:
        with Locations((0, (length / 2) - hole_offset)):
            Circle(radius=hole_radius)
    extrude(amount=-thickness, mode=Mode.SUBTRACT)

parser = argparse.ArgumentParser(description="Build parametric key tag STL and optional screenshot.")
parser.add_argument(
    "--screenshot",
    type=Path,
    default=None,
    help="Optional PNG output path to capture from OCP CAD Viewer",
)
args = parser.parse_args()

# Common CAD screenshot theme (matches darkglass-anagram & pedalboard screenshots)
THEME_CHARCOAL_RGB = (0.22, 0.22, 0.25)
THEME_EDGE_RGB = (0.73, 0.74, 0.76)


def render_fallback_screenshot(part, out_path: Path) -> None:
    """Render an orthographic isometric B-rep screenshot with transparent background."""
    import tempfile
    import vtk

    with tempfile.TemporaryDirectory() as tmp:
        tmp_stl = Path(tmp) / "part.stl"
        export_stl(part, str(tmp_stl), tolerance=0.005, angular_tolerance=0.05)

        reader = vtk.vtkSTLReader()
        reader.SetFileName(str(tmp_stl))
        reader.Update()

        mapper = vtk.vtkPolyDataMapper()
        mapper.SetInputConnection(reader.GetOutputPort())
        mapper.SetResolveCoincidentTopologyToPolygonOffset()

        actor = vtk.vtkActor()
        actor.SetMapper(mapper)
        actor.GetProperty().SetColor(*THEME_CHARCOAL_RGB)
        actor.GetProperty().SetAmbient(0.58)
        actor.GetProperty().SetDiffuse(0.45)
        actor.GetProperty().SetSpecular(0.05)

        # Sample B-rep edges for crisp CAD outlines
        pts = vtk.vtkPoints()
        lines = vtk.vtkCellArray()
        for edge in part.edges():
            n_seg = 24 if edge.geom_type != GeomType.LINE else 2
            params = [i / n_seg for i in range(n_seg + 1)]
            ids = []
            for t in params:
                p = edge.position_at(t)
                ids.append(pts.InsertNextPoint(p.X, p.Y, p.Z))
            for i in range(len(ids) - 1):
                seg = vtk.vtkLine()
                seg.GetPointIds().SetId(0, ids[i])
                seg.GetPointIds().SetId(1, ids[i + 1])
                lines.InsertNextCell(seg)

        edge_pd = vtk.vtkPolyData()
        edge_pd.SetPoints(pts)
        edge_pd.SetLines(lines)
        edge_mapper = vtk.vtkPolyDataMapper()
        edge_mapper.SetInputData(edge_pd)
        edge_actor = vtk.vtkActor()
        edge_actor.SetMapper(edge_mapper)
        edge_actor.GetProperty().SetColor(*THEME_EDGE_RGB)
        edge_actor.GetProperty().SetLineWidth(1.5)

        ren = vtk.vtkRenderer()
        ren.AddActor(actor)
        ren.AddActor(edge_actor)
        ren.SetBackground(0.0, 0.0, 0.0)
        ren.SetBackgroundAlpha(0.0)

        cam = ren.GetActiveCamera()
        cam.ParallelProjectionOn()
        cam.SetFocalPoint(0.0, 0.0, thickness / 2.0)
        cam.SetPosition(80.0, -80.0, 75.0)
        cam.SetViewUp(0.0, 0.0, 1.0)
        ren.ResetCamera()
        cam.Zoom(0.75)
        ren.ResetCameraClippingRange()

        win = vtk.vtkRenderWindow()
        win.SetOffScreenRendering(1)
        win.SetAlphaBitPlanes(1)
        win.AddRenderer(ren)
        win.SetSize(1294, 1352)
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


# Display the key tag in OCP Viewer
saved = False
try:
    show_kwargs = {
        "names": ["key_tag"],
        "colors": [(*THEME_CHARCOAL_RGB, 1.0)],
    }
    if args.screenshot is not None:
        show_kwargs["reset_camera"] = Camera.ISO
    show(key_tag.part, **show_kwargs)
    if args.screenshot is not None:
        args.screenshot.parent.mkdir(parents=True, exist_ok=True)
        save_screenshot(str(args.screenshot.resolve()), port=3939)
        saved = args.screenshot.exists() and args.screenshot.stat().st_size > 0
        if saved:
            print(f"Saved screenshot: {args.screenshot}")
except Exception as exc:
    print(f"OCP CAD Viewer not available: {exc}")

if args.screenshot is not None and not saved:
    render_fallback_screenshot(key_tag.part, args.screenshot)
    print(f"Saved fallback screenshot: {args.screenshot}")

# Export the key tag to STL
builds_dir = Path(__file__).resolve().parent.parent / "builds"
builds_dir.mkdir(parents=True, exist_ok=True)
export_stl(key_tag.part, str(builds_dir / "key_tag.stl"))
