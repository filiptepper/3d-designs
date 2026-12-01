# 3D Designs — Agent Context

Parametric 3D models in **build123d** (Python, millimeters) targeting a **Bambu Lab A1** (`0.4 mm` nozzle, PLA / PETG).

## Environment & Scripts

- **Python**: Run scripts with `.venv/bin/python` (`build123d==0.13.0`, `ocp-vscode`, `vtk==9.6.2` in `requirements.txt`).
- **Exports**: Write generated `.stl` and `.3mf` files to `builds/` (`Path(__file__).resolve().parent / "builds"`, `mkdir(parents=True, exist_ok=True)`), never the repo root. `builds/*`, `profiles/*`, and `*.stl` are gitignored.
- **OCP CAD Viewer**: Render models with `ocp_vscode.show(...)` wrapped in `try ... except Exception:` so scripts succeed headless when the viewer is closed.
- **Screenshots**: Follow [`docs/screenshot-guide.md`](docs/screenshot-guide.md) for `prints/*.png` renders (transparent RGBA background, common colour theme, `ocp_vscode.save_screenshot(..., port=3939)` with VTK B-rep fallback).
- **New variants**: When modifying an existing part into a new variant or dimension, save to a new script/output filename unless asked to overwrite.

## Bambu Studio Profiles & Slicing

- **Profile storage**: Save project process presets in `profiles/` named `<Layer> <Description> @BBL A1.json`, with matching `"name"` and `"print_settings_id"` fields and a valid `"inherits"` base preset (e.g. `"0.12mm High Quality @BBL A1"`).
- **Making profiles visible in Bambu Studio**: `bambu-printer` MCP's `save_template` writes to `/Users/filiptepper/Sync/bambu/templates/` for MCP slicing, which Bambu Studio does **not** read. To make a profile appear in Bambu Studio, also symlink or copy it to `/Users/filiptepper/Library/Application Support/BambuStudio/user/4039345273/process/` and instruct the user to restart/refresh Bambu Studio.
- **Overhangs above part geometry**: `support_on_build_plate_only: "1"` suppresses supports when overhangs sit above the part's own base plate (e.g. T-slot wings above a flat plate). Use `"0"` when supports must rest on the model itself.
- **Bed adhesion & head collisions**: On tall, narrow, or flared-overhang parts, default fast Bambu profiles (`200 mm/s` outer wall, `700 mm/s` travel, no brim) curl and knock prints off the bed. Add an outer brim (`brim_type: "outer_only"`, `5–8 mm`), slow outer walls (`30–60 mm/s`), and prefer `gyroid` infill over `grid` to avoid nozzle-crossing strikes.
- **Orientation**: Prefer placing visible flat faces down on the build plate (e.g. Smooth PEI) over relying on top-surface ironing.

## High-Quality Printing Workflow

- When asked to **"prepare the model for high quality printing"** or to tune PLA/PETG print quality, read [`docs/high-quality-print-guide.md`](docs/high-quality-print-guide.md) first, apply its 10-step decision flow and material checklist, export the model and profile to Bambu Studio, and explain each decision.
