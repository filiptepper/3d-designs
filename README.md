# build123d 3D Designs

This repository contains parametric 3D models designed using **[build123d](https://github.com/gumyr/build123d)**, a modern Python-based CAD programming library.

---

## Included Models

### 1. Darkglass Anagram Cover v2
* **Cover Script:** [`darkglass-anagram-cover/darkglass-anagram-cover-v2.py`](darkglass-anagram-cover/darkglass-anagram-cover-v2.py)
* **Frame Script:** [`darkglass-anagram-cover/darkglass-anagram-plexiglass-frame.py`](darkglass-anagram-cover/darkglass-anagram-plexiglass-frame.py)
* **Assembly Preview (OCP CAD Viewer only, no STL):** [`darkglass-anagram-cover/darkglass-anagram-cover-assembly.py`](darkglass-anagram-cover/darkglass-anagram-cover-assembly.py)
* **Assembly & Mounting Guide:** [docs/darkglass-anagram-cover.md](docs/darkglass-anagram-cover.md)
* **Description**: A precise, protective cover/shell custom-built for the Darkglass Anagram device with a magnet-mounted $2.0\,\text{mm}$ plexiglass screen protector.

![Darkglass Anagram Cover Assembly](prints/darkglass-anagram-cover-assembly.png)

---

### 2. Key Tag
* **Script:** [`key-tag/key-tag.py`](key-tag/key-tag.py)
* **Guide:** [docs/key-tag.md](docs/key-tag.md)
* **Description**: A basic parametric key tag / keyring template (`15 × 50 × 2 mm`, `Ø4 mm` keyring hole). Easily customizable in dimensions (width, length, thickness, hole size, offsets, and corner radius).

![Key Tag](prints/key-tag.png)

---

### 3. Elevated 20-Series Aluminum Extrusion Stage Pedalboard
* **Side Legs:** [`extrusion-pedalboard/extrusion-pedalboard-legs.py`](extrusion-pedalboard/extrusion-pedalboard-legs.py)
* **T-Slot Sliders:** [`extrusion-pedalboard/extrusion-pedalboard-slider-bottom.py`](extrusion-pedalboard/extrusion-pedalboard-slider-bottom.py) (`27 x 50 mm`), [`extrusion-pedalboard/extrusion-pedalboard-slider-top.py`](extrusion-pedalboard/extrusion-pedalboard-slider-top.py) (`37 x 50 mm` asymmetric)
* **Assembly & Rails Preview:** [`extrusion-pedalboard/extrusion-pedalboard-assembly.py`](extrusion-pedalboard/extrusion-pedalboard-assembly.py)
* **Documentation & Specs:** [docs/extrusion-pedalboard.md](docs/extrusion-pedalboard.md)
* **Description**: Parametric stage pedalboard engineered around four slotted 2020 aluminum extrusions ($400\,\text{mm}$ span, $10.0^\circ$ incline, $+12.0\,\text{mm}$ lift) with elevated 3D-printed side cheeks and 6 mm Type-B T-slot pedal sliders.

![LINK-400 Extrusion Pedalboard Assembly](prints/pedalboard-assembly.png)

* **3D Printable Parts (exported to `builds/`):**
  * `builds/pedalboard_leg_elevated_l.stl` & `builds/pedalboard_leg_elevated_r.stl`: Elevated left/right cheeks with stencil custom logo cutout ($\varnothing 6.5\,\text{mm}$ through-bolt holes on all 4 rails; flip outer-face-down for support-free sockets).
  * `builds/slider_2020_T-slot6_typeB_27x50.stl` & `builds/pedalboard_slider_top_37x50.stl`: Symmetric and asymmetric 2020 T-slot mounting plates.
* **Assembly Reference Model (exported to `builds/`):**
  * `builds/pedalboard_extrusion_assembly_v2.stl`: Complete assembled pedalboard with 2020 rails and legs.

---

## Getting Started

### Prerequisites
Make sure you have Python installed (3.9+ recommended). Set up a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate  # On macOS/Linux
# or
.venv\Scripts\activate     # On Windows
```

### Installation
Install the required packages:

```bash
pip install -r requirements.txt
```

### Generating & Viewing Models
To generate models and visualize them in VS Code / Antigravity IDE:
1. Install the **OCP CAD Viewer** extension in VS Code.
2. Open the viewer panel (`Ctrl+Shift+P` $\rightarrow$ `OCP CAD Viewer: Open viewer`).
3. Run any design script:
   ```bash
   # Elevated 2020 extrusion pedalboard (full assembly export)
   .venv/bin/python extrusion-pedalboard/extrusion-pedalboard-assembly.py --export

   # Darkglass Anagram protective cover
   .venv/bin/python darkglass-anagram-cover/darkglass-anagram-cover-v2.py

   # Parametric key tag
   .venv/bin/python key-tag/key-tag.py
   ```
4. The generated STL files will be exported to `builds/` and rendered interactively in the 3D viewer.

---

## License

This work is licensed under a **Creative Commons Attribution-NonCommercial 4.0 International License (CC BY-NC 4.0)**.

[![License: CC BY-NC 4.0](https://licensebuttons.net/l/by-nc/4.0/88x31.png)](https://creativecommons.org/licenses/by-nc/4.0/)
