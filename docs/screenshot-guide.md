# CAD Screenshot Guide

Standard workflow for generating consistent, transparent-background assembly and part screenshots in `prints/*.png`.

## Common Colour Theme

Match existing renders (`prints/darkglass-anagram-cover-assembly.png`, `prints/pedalboard-assembly.png`):

| Role | RGBA (0–1) | Notes |
| --- | --- | --- |
| Background | `(0.0, 0.0, 0.0, 0.0)` | Transparent PNG (`RGBA`, corner alpha `0`) |
| Primary body (matte charcoal) | `(0.22, 0.22, 0.25, 1.0)` | Main printed enclosure/part (`#383840`) |
| B-rep edges | `(0.73, 0.74, 0.76, 1.0)` | Crisp CAD edge lines (`1.5 px`) |
| Accent / secondary part | `(0.95, 0.45, 0.10, 1.0)` | Highlight orange (frames, mockups) |
| Metal / aluminum rail | `(0.75, 0.76, 0.78, 1.0)` | Anodized silver extrusions / hardware |
| Transparent cover / glass | `(0.15, 0.70, 0.90, 0.45)` | Translucent cyan plexiglass |

## Primary Path: OCP CAD Viewer (`ocp_vscode`)

When VS Code's OCP CAD Viewer is running on port `3939`:

```python
from ocp_vscode import Camera, save_screenshot, show

show(
    part,
    names=["part_name"],
    colors=[(0.22, 0.22, 0.25, 1.0)],
    reset_camera=Camera.ISO,
)
save_screenshot(str(out_path.resolve()), port=3939)
```

* Pass `port=3939` explicitly to `save_screenshot` (`port=None` raises `ValueError` in `ocp_viewer_core.websocket`).
* Remove any pre-existing target file before calling `save_screenshot` so you can verify a fresh file was written.

## Headless Fallback: VTK B-Rep Renderer

When the viewer is closed, fall back to offscreen VTK (`vtk==9.6.2` in `.venv`) with B-rep edges sampled from `part.edges()`:

1. Export the `build123d` solid to a temporary fine STL (`tolerance=0.005, angular_tolerance=0.05`).
2. Configure the main actor with `SetColor(0.22, 0.22, 0.25)`, `SetAmbient(0.58)`, `SetDiffuse(0.45)`, `SetSpecular(0.05)`, and `SetResolveCoincidentTopologyToPolygonOffset()`.
3. Sample `part.edges()` (`2` points for `GeomType.LINE`, `24` segments for curves) into a `vtkPolyData` line actor with `SetColor(0.73, 0.74, 0.76)` and `SetLineWidth(1.5)`.
4. Use orthographic isometric framing (`cam.ParallelProjectionOn()`, `SetPosition(80, -80, 75)`, `SetViewUp(0, 0, 1)`, `ResetCamera()`, `Zoom(0.75)`).
5. Enable true alpha transparency:
   * `ren.SetBackground(0.0, 0.0, 0.0)` and `ren.SetBackgroundAlpha(0.0)`
   * `win.SetOffScreenRendering(1)`, `win.SetAlphaBitPlanes(1)`, `win.SetSize(1294, 1352)`, `win.SetMultiSamples(4)`
   * `w2i.SetInputBufferTypeToRGBA()`

See [`key-tag/key-tag.py`](../key-tag/key-tag.py) for the reference implementation.

## Verification

Confirm transparent background (`[0, 0, 0, 0]`) and RGBA shape before committing:

```bash
.venv/bin/python -c "
import PIL.Image, numpy as np
arr = np.array(PIL.Image.open('prints/<name>.png'))
print(arr.shape, 'corner:', arr[0, 0].tolist())
"
```
