"""Reusable Tkinter widget for previewing research form layouts only."""
import tkinter as tk
from tkinter import ttk
from .layouts import FORM_LAYOUTS


class ResearchPanel(ttk.LabelFrame):
    """Display a collapsible, category-dependent form mockup.

    Entries are visual placeholders; no values are collected or persisted.
    There is deliberately no generation action or file access.
    """

    def __init__(self, parent, **kwargs):
        super().__init__(parent, text='Research experiment setup', padding=14, **kwargs)
        self.columnconfigure(0, weight=1)
        self.enabled = tk.BooleanVar(master=self, value=False)
        self.category = tk.StringVar(master=self, value=next(iter(FORM_LAYOUTS), ''))
        ttk.Checkbutton(
            self, text='Generate attack G-code (interface preview)',
            variable=self.enabled, command=self._toggle,
        ).grid(row=0, column=0, sticky='w')

        self.body = ttk.Frame(self, padding=(0, 12, 0, 0))
        self.body.columnconfigure(0, weight=1)
        ttk.Label(self.body, text='Attack type').grid(row=0, column=0, sticky='w')
        self.selector = ttk.Combobox(
            self.body, textvariable=self.category, values=tuple(FORM_LAYOUTS),
            state='readonly', width=34,
        )
        self.selector.grid(row=1, column=0, sticky='ew', pady=(4, 12))
        self.selector.bind('<<ComboboxSelected>>', self._render_form)
        ttk.Separator(self.body).grid(row=2, column=0, sticky='ew', pady=(0, 10))
        self.heading = ttk.Label(self.body, font=('TkDefaultFont', 11, 'bold'))
        self.heading.grid(row=3, column=0, sticky='w')
        ttk.Label(
            self.body, text='Illustrative labels only; final fields and units are pending research specifications.',
            wraplength=330, justify='left',
        ).grid(row=4, column=0, sticky='w', pady=(4, 10))
        self.form = ttk.Frame(self.body)
        self.form.grid(row=5, column=0, sticky='ew')
        self.form.columnconfigure(1, weight=1)
        self.generate = ttk.Button(self.body, text='Generate manipulated G-code', state='disabled')
        self.generate.grid(row=6, column=0, sticky='ew', pady=(14, 6))
        ttk.Label(
            self.body, text='UI prototype only. No G-code is read, modified or generated.',
            wraplength=330, justify='left', foreground='#555555',
        ).grid(row=7, column=0, sticky='w')
        self._render_form()
        self._toggle()

    def _toggle(self):
        if self.enabled.get():
            self.body.grid(row=1, column=0, sticky='ew')
        else:
            self.body.grid_remove()

    def _render_form(self, _event=None):
        for widget in self.form.winfo_children():
            widget.destroy()
        name = self.category.get()
        self.heading.configure(text=name + ' - example parameters')
        labels = FORM_LAYOUTS.get(name, ())
        if not labels:
            ttk.Label(self.form, text='Parameter layout pending.').grid(row=0, column=0, sticky='w')
        for row, label in enumerate(labels):
            ttk.Label(self.form, text=label).grid(row=row, column=0, sticky='w', padx=(0, 10), pady=5)
            entry = ttk.Entry(self.form, width=18)
            entry.insert(0, 'TBD')
            entry.configure(state='readonly')
            entry.grid(row=row, column=1, sticky='ew', pady=5)
