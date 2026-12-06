import tempfile
import unittest
from pathlib import Path
from core.gcode_parser import parse_gcode
from visualization.layer_viewer import LayerPlot

class ViewerTest(unittest.TestCase):
    def parse(self, text):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'test.gcode'; p.write_text(text)
            return parse_gcode(p)

    def test_relative_and_features(self):
        m=self.parse('''G90
M83
G1 X99 Y99 E2
; CHANGE_LAYER
; Z_HEIGHT: 0.2
G1 X0 Y0 Z0.2
; FEATURE: Outer wall
G1 X10 E1
G1 Y10 E1
G1 X0 E-1
; FEATURE: Inner wall
G1 X2 Y2
G1 X8 E.5
; CHANGE_LAYER
; Z_HEIGHT: 0.4
G1 Z.4
; FEATURE: Internal solid infill
G1 X2 E.5
; FEATURE: Custom
G1 X100 E10
''')
        self.assertEqual([l.z for l in m.layers],[.2,.4])
        self.assertEqual(m.layers[0].segment_count,3)
        self.assertEqual(m.layers[1].segment_count,1)
        self.assertEqual(m.bounds,(0,10,0,10))
        p=LayerPlot(); p.set_model(m); p.show_layer(1)
        self.assertEqual(len(p.collections['Infill'].get_segments()),1)

    def test_absolute_and_g92(self):
        m=self.parse('''G90
M82
;LAYER:0
G1 Z.2
;TYPE:WALL-OUTER
G1 X5 E1
G92 E0
G1 X10 E1
G1 X15 E1
G92 X0
G1 X5 E2
''')
        self.assertEqual(m.layers[0].segment_count,3)
        self.assertEqual(m.layers[0].paths['Outer wall'][-1],((15,0),(20,0)))

    def test_arc_and_z_fallback(self):
        m=self.parse('''G90
M83
G1 X5 Y0 Z.2
G3 X0 Y5 I-5 J0 E1
G1 Z.4
G1 X5 E1
''')
        self.assertEqual(len(m.layers),2)
        self.assertGreater(m.layers[0].segment_count,10)
        self.assertEqual(m.layers[1].segment_count,1)
        self.assertTrue(m.warnings)

if __name__=='__main__': unittest.main()
