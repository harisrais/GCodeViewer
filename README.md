# GCodeSecurityLab - frontend layout prototype

This is a standalone Python/Tkinter visual prototype of the research setup panel. It does not include the prior G-code viewer, a parser, manipulation algorithms, an output generator, or printer communication. The viewer area and filename are illustrative placeholders. The Generate button is disabled.

## Run on Windows

Extract the ZIP, open a terminal in the extracted `GCodeSecurityLab_frontend` directory and run:

```powershell
python demo_frontend.py
```

Python 3 with Tkinter is sufficient. No pip packages are required. On Linux, Tkinter may need to be installed separately (`python3-tk` on Ubuntu).

## Structure

- `modules/research_panel/layouts.py`: independent display-label lists, one for each category.
- `modules/research_panel/panel.py`: generic collapsible Tkinter panel and presentation-only layout rendering.
- `demo_frontend.py`: standalone window with a placeholder viewer area.
- `tests/test_frontend.py`: tests for visibility, layout switching and disabled generation.

For visual changes, edit the label tuples in `layouts.py`. No UI changes are necessary to display additional labels or categories. All current labels are provisional; the Clean Cavity example includes the illustrative labels mentioned by the researcher, not a verified attack specification. The other categories have only the two example layer labels. All entries are read-only placeholders and the prototype does not process their values.

## UI tests

```powershell
python -m unittest discover -s tests -v
```

A graphical display is needed for Tkinter tests. On Linux with Xvfb, use `xvfb-run -a python -m unittest discover -s tests -v`.
