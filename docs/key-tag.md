# Parametric Key Tag

Simple, customizable keyring tag built in `build123d` for fast, support-free FDM printing.

![Key Tag](../prints/key-tag.png)

## Files

* **Script:** [`key-tag.py`](../key-tag/key-tag.py)
* **Exported STL:** `builds/key_tag.stl` (gitignored)

## Default Dimensions

| Parameter | Value | Description |
| --- | --- | --- |
| `width` | `15.0 mm` | Tag width |
| `length` | `50.0 mm` | Tag length |
| `thickness` | `2.0 mm` | Plate thickness |
| `corner_radius` | `3.0 mm` | Outer vertical corner fillet |
| `hole_radius` | `2.0 mm` | Keyring hole radius (`4.0 mm` diameter) |
| `hole_offset` | `6.0 mm` | Hole center distance from top edge |

## Usage & Printing

1. Generate the STL:
   ```bash
   .venv/bin/python key-tag/key-tag.py
   ```
2. Print flat on the build plate (`Z = 0`), `0.20 mm` layers, `2–3` walls, `15–25%` infill, **no supports**.
