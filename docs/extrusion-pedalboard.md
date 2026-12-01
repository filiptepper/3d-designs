# LINK-400 Elevated 2020 Extrusion Stage Pedalboard

Parametric 20-series slotted aluminum extrusion pedalboard (`400 mm` span, `10.0°` incline, `+12.0 mm` vertical lift) with 3D-printed side cheeks and T-slot pedal mounting sliders.

![LINK-400 Extrusion Pedalboard Assembly](../prints/pedalboard-assembly.png)

## Files

* **Elevated Side Legs:** [`extrusion-pedalboard-legs.py`](../extrusion-pedalboard/extrusion-pedalboard-legs.py) $\rightarrow$ `builds/pedalboard_leg_elevated_l.stl`, `builds/pedalboard_leg_elevated_r.stl`
* **Symmetric Bottom Slider (27 x 50 mm):** [`extrusion-pedalboard-slider-bottom.py`](../extrusion-pedalboard/extrusion-pedalboard-slider-bottom.py) $\rightarrow$ `builds/slider_2020_T-slot6_typeB_27x50.stl`
* **Asymmetric Top Slider (37 x 50 mm):** [`extrusion-pedalboard-slider-top.py`](../extrusion-pedalboard/extrusion-pedalboard-slider-top.py) $\rightarrow$ `builds/pedalboard_slider_top_37x50.stl`
* **Assembly, Rails & Clearances:** [`extrusion-pedalboard-assembly.py`](../extrusion-pedalboard/extrusion-pedalboard-assembly.py) $\rightarrow$ `builds/pedalboard_extrusion_assembly_v2.stl` (with `--export`)

## Platform Geometry & Clearances

* **Deck Slope & Elevation:** `10.0°` incline lifted `+12.0 mm` in `Z` along the `80.0°` stance line ($\Delta Y = -2.12\,\text{mm}$), keeping the base pads flat on `Z = 0.0`.
* **4x 2020 Rails (`400.0 mm` span, defined in `extrusion-pedalboard-assembly.py`):** Seated `12.70 mm` deep inside `20.50 x 20.50 mm` cheek pockets (`X = 6.35 .. 406.35 mm`, center `X = 206.35 mm`), with `6.50 mm` through-bolt holes on all 4 rails for M5/M6 core bolts.
* **Rail Centers `(Y, Z)` & Bottom Clearance (`Z = 0` is floor):**
  * Rail 1 (Front): `(12.05, 33.87) mm`, bottom `Z = [22.29, 25.76] mm`
  * Rail 2 (Mid-Front): `(61.29, 42.56) mm`, bottom `Z = [30.98, 34.45] mm`
  * Rail 3 (Mid-Rear): `(110.53, 51.24) mm`, bottom `Z = [39.66, 43.13] mm`
  * Rail 4 (Rear): `(159.77, 59.92) mm`, bottom `Z = [48.34, 51.81] mm`

## Element Breakdown

### 1. Side Legs (`extrusion-pedalboard-legs.py`)
* `19.05 mm` solid cheek wall (`CHEEK_WALL_T`), flat base pads at `Z = 0.0`, and straight `Ø6.5 mm` through-bolt holes on all 4 rails. (Note: `RIM_LIP_T` border extrusion in `build_elevated_leg` sits inside `X = 0..2.5 mm` due to `bd.Locations` on `extrude`, leaving the outer face flat.)
* `25.0 mm` wide stencil through-hole custom geometric logo (mirrored between left and right cheeks) with zero floating islands.
* `orient_leg_flat` exports onto the inner socket face (`Z = 0`); flip `180°` outer-face-down in the slicer (`pedalboard_legs_petg_sturdy_a1.3mf`) so the `20.5 x 20.5 mm` sockets print open upward with zero bridging.

### 2. Rail Sliders (`extrusion-pedalboard-slider-bottom.py`, `extrusion-pedalboard-slider-top.py`)
* **Bottom / Symmetric Slider:** `27.0 x 50.0 mm` plate (`3.0 mm` thick, `2.0 mm` corner radius) centered over a 2020 Type-B 6 mm T-slot tongue.
* **Top / Asymmetric Slider:** `37.0 x 50.0 mm` plate split `10.0 mm` (flush with the outer edge of a 2020 rail) and `27.0 mm` (`17.0 mm` overhang over the rail gap).

## Running & Capturing Assembly

```bash
# Build individual printable STLs
.venv/bin/python extrusion-pedalboard/extrusion-pedalboard-legs.py
.venv/bin/python extrusion-pedalboard/extrusion-pedalboard-slider-bottom.py
.venv/bin/python extrusion-pedalboard/extrusion-pedalboard-slider-top.py

# Full assembly preview, STL export, and transparent screenshot
.venv/bin/python extrusion-pedalboard/extrusion-pedalboard-assembly.py --export --screenshot prints/pedalboard-assembly.png
```

## Bambu Lab A1 Print Profiles (`profiles/`, gitignored)

* **Fit-check PLA draft:** `0.28mm Ultra-Light Throwaway Draft - Pedalboard Legs @BBL A1.json` (`1` wall, `5%` lightning infill).
* **Final tour-grade PETG:** `0.16mm High Quality Sturdy - PETG @BBL A1.json` (`5` walls, `25%` gyroid, `60 mm/s` outer wall) paired with `Generic PETG - High Strength @BBL A1.json` (`255 °C` nozzle, `80 °C` Textured PEI, `20–50%` fan).
