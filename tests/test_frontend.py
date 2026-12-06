import tkinter as tk
import unittest
from tkinter import ttk
from modules.research_panel import ResearchPanel
from modules.research_panel.layouts import FORM_LAYOUTS


class TestResearchPanel(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.root.withdraw()
        self.panel = ResearchPanel(self.root)
        self.panel.pack()

    def tearDown(self):
        self.root.destroy()

    def test_toggle(self):
        self.assertEqual(self.panel.body.winfo_manager(), '')
        self.panel.enabled.set(True)
        self.panel._toggle()
        self.assertEqual(self.panel.body.winfo_manager(), 'grid')
        self.panel.enabled.set(False)
        self.panel._toggle()
        self.assertEqual(self.panel.body.winfo_manager(), '')

    def test_every_category_layout(self):
        for name, labels in FORM_LAYOUTS.items():
            with self.subTest(name=name):
                self.panel.category.set(name)
                self.panel._render_form()
                actual = [w.cget('text') for w in self.panel.form.winfo_children() if isinstance(w, ttk.Label)]
                self.assertEqual(actual, list(labels))
                entries = [w for w in self.panel.form.winfo_children() if isinstance(w, ttk.Entry)]
                self.assertEqual(len(entries), len(labels))
                self.assertTrue(all(str(w.cget('state')) == 'readonly' for w in entries))

    def test_generation_disabled(self):
        self.assertTrue(self.panel.generate.instate(['disabled']))
        self.assertEqual(str(self.panel.generate.cget('command')), '')


if __name__ == '__main__':
    unittest.main()
