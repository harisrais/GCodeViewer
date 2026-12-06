# G-code Viewer v1.0

A read-only, 2D layer viewer for plain-text FDM printer G-code. This is a modular starting point, not a slicer or printer controller.

## Run on Windows

Extract this ZIP, open PowerShell in the extracted `GCodeViewer` folder, and run:

```powershell
py -m pip install -r requirements.txt
py app.py
```

If you normally use `python`, substitute it for `py`. A standard Python installation includes Tkinter. Linux users may need the distribution's `python3-tk` package; macOS users should use a Python distribution with Tk support.

A file picker opens automatically. You can also open a new file later, or start with `python app.py path/to/file.gcode`.

## Controls

- Slider, typed layer number + Enter/Go, or Previous/Next buttons.
- Independently toggle extrusion features on the right.
- Matplotlib toolbar provides pan, zoom, home, and image export.
- Fit printed objects or fit build plate (when bed metadata is available).
- Layers are numbered 1 through N in the UI; Z is in millimeters.

## Architecture

- `core/data_models.py`: shared print and layer data models and feature categories.
- `core/gcode_parser.py`: parses coordinates, extrusion modes, slicer comments, and common XY arcs into `PrintModel` / `Layer` objects.
- `visualization/layer_viewer.py`: draws the selected layer using Matplotlib line collections. No Tkinter dependency.
- `app.py`: Tkinter file picker, layer controls, and feature filters.
- `modules/`: reserved for future analysis modules.
- `tests/test_viewer.py`: automated parser and renderer checks.
- `samples/5ObjPLA.gcode`: sample print with 20 layers.

## Scope and limitations

Only positive-E XY paths are shown; no printer commands are executed. Travel, retraction-only and stationary priming are omitted. Paths are centerlines with fixed screen stroke width, not simulated bead volumes. Orca/Bambu/Prusa-style comments and common Cura layer/type comments are supported; feature mapping depends on annotations. Cura's generic SKIN label is grouped into infill rather than guessing top/bottom. When no explicit layers are present, planar extrusion Z is used as a fallback, which may include purge paths or produce incorrect results for nonplanar/sequential printing. Custom extrusion is excluded when labeled Custom; not all dialects label startup/end routines. Common XY I/J and R arcs are approximated by chords; non-XY arcs are skipped with a warning. Firmware-specific coordinate resets, macros, multi-tool extrusion semantics, and unusual retraction compensation are not fully simulated. Binary G-code and compressed printer-specific formats are not supported.

## Tests

```powershell
py -m unittest discover -s tests -v
```

The project was tested with the supplied OrcaSlicer `5ObjPLA.gcode` (20 layers). The original G-code is included in `samples/`; open it from the file picker or run `py app.py samples/5ObjPLA.gcode`.

## Git synchronization

Create an empty private GitHub repository (without a starter README), then run from the project root:

```powershell
git init
git add .
git commit -m "Initial modular G-code viewer"
git branch -M main
git remote add origin https://github.com/vsucyber/GCodeViewer.git
git push -u origin main
```

Replace the remote URL if your repository has a different owner or name. The `.gitignore` excludes local environments, caches, generated builds, and arbitrary G-code files; the included sample is explicitly allowed. For future changes, pull, edit, test, commit, and push.
