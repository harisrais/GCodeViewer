"""G-code Viewer v1. Run with: python app.py"""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
import sys

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from core.gcode_parser import parse_gcode
from core.data_models import FEATURES
from visualization.layer_viewer import LayerPlot


class GCodeViewer(tk.Tk):
    def __init__(self, filename=None, prompt=True):
        super().__init__()
        self.title('G-code Viewer | Layer inspection')
        self.geometry('1120x760')
        self.minsize(820,590)
        self.model = None
        self.index = 0
        self.syncing = False
        self.plot = LayerPlot()
        self.option_add('*Font', ('Segoe UI', 10))
        style = ttk.Style(self)
        if 'clam' in style.theme_names(): style.theme_use('clam')
        style.configure('Title.TLabel', font=('Segoe UI', 17, 'bold'))
        style.configure('Small.TLabel', font=('Segoe UI', 9), foreground='#526174')
        self._build()
        self.bind('<Control-o>', lambda _: self.open_file())
        if filename:
            self.after(50, lambda: self.load_file(filename))
        elif prompt:
            self.after(100, self.open_file)

    def _build(self):
        header = ttk.Frame(self, padding=(16,12))
        header.pack(fill='x')
        ttk.Label(header,text='G-code Viewer',style='Title.TLabel').pack(side='left')
        ttk.Button(header,text='Open G-code...',command=self.open_file).pack(side='right')
        self.filename = ttk.Label(header,text='No file loaded',style='Small.TLabel')
        self.filename.pack(side='left',padx=16)
        body = ttk.Frame(self,padding=(12,0,12,4))
        body.pack(fill='both',expand=True)
        graph = ttk.Frame(body)
        graph.pack(side='left',fill='both',expand=True)
        self.canvas = FigureCanvasTkAgg(self.plot.figure,master=graph)
        self.canvas.get_tk_widget().pack(fill='both',expand=True)
        self.toolbar = NavigationToolbar2Tk(self.canvas,graph,pack_toolbar=False)
        self.toolbar.update()
        self.toolbar.pack(side='bottom',fill='x',before=self.canvas.get_tk_widget())
        side = ttk.Frame(body,padding=(14,5,4,4),width=220)
        side.pack(side='right',fill='y',before=graph)
        ttk.Label(side,text='Extrusion features',font=('Segoe UI',11,'bold')).pack(anchor='w',pady=(3,10))
        self.visible = {}
        for role,color in FEATURES.items():
            r=ttk.Frame(side)
            r.pack(fill='x',pady=4)
            swatch=tk.Canvas(r,width=18,height=15,highlightthickness=0,bg=self.cget('background'))
            swatch.create_line(2,8,16,8,fill=color,width=4)
            swatch.pack(side='left',padx=(0,6))
            v=tk.BooleanVar(value=True)
            self.visible[role]=v
            ttk.Checkbutton(r,text=role,variable=v,command=lambda role=role: self.plot.set_visible(role,self.visible[role].get())).pack(side='left')
        ttk.Separator(side).pack(fill='x',pady=14)
        ttk.Button(side,text='Fit printed objects',command=lambda:self.fit(False)).pack(fill='x',pady=3)
        ttk.Button(side,text='Fit build plate',command=lambda:self.fit(True)).pack(fill='x',pady=3)
        self.details = ttk.Label(side,text='Open a file to inspect\nits extrusion paths.',justify='left',wraplength=205,style='Small.TLabel')
        self.details.pack(anchor='w',pady=12)
        ttk.Label(side,text='Use the toolbar to zoom\nand pan. Only extrusion\npaths are displayed.',style='Small.TLabel',justify='left').pack(anchor='w',pady=8)

        footer = ttk.Frame(self,padding=(16,7,16,12))
        footer.pack(side='bottom',fill='x',before=body)
        r = ttk.Frame(footer)
        r.pack(fill='x')
        self.layer_label = ttk.Label(r,text='Layer —',font=('Segoe UI',11,'bold'))
        self.layer_label.pack(side='left')
        self.layer_entry = ttk.Spinbox(r,from_=1,to=1,width=7,command=self.entry_changed)
        self.layer_entry.pack(side='right',padx=(8,0))
        self.layer_entry.bind('<Return>',self.entry_changed)
        self.layer_entry.bind('<FocusOut>',self.entry_changed)
        self.layer_entry.bind('<KP_Enter>',self.entry_changed)
        self.layer_entry.set('1')
        ttk.Button(r,text='Go',width=5,command=self.entry_changed).pack(side='right')
        ttk.Label(r,text='Go to layer:').pack(side='right',padx=6)
        r2=ttk.Frame(footer)
        r2.pack(fill='x',pady=(8,3))
        self.prev = ttk.Button(r2,text='Previous',width=9,command=lambda:self.select_layer(self.index-1))
        self.prev.pack(side='left')
        self.next = ttk.Button(r2,text='Next',width=9,command=lambda:self.select_layer(self.index+1))
        self.next.pack(side='right')
        self.slider = ttk.Scale(r2,from_=1,to=1,orient='horizontal',command=self.slider_changed)
        self.slider.pack(side='left',fill='x',expand=True,padx=12)
        self.status = ttk.Label(footer,text='Ready',style='Small.TLabel',wraplength=1000)
        self.status.pack(anchor='w',pady=(4,0))
        self._enable(False)

    def _enable(self, enabled):
        for widget in (self.slider,self.layer_entry,self.prev,self.next):
            widget.state(['!disabled'] if enabled else ['disabled'])

    def open_file(self):
        path = filedialog.askopenfilename(parent=self,title='Select a G-code file',filetypes=[('G-code files','*.gcode *.gco *.gc'),('All files','*.*')])
        if path: self.load_file(path)

    def load_file(self,path):
        self.configure(cursor='watch')
        self.status.configure(text='Parsing G-code...')
        self.update_idletasks()
        try:
            model = parse_gcode(path)
        except Exception as exc:
            self.status.configure(text='Could not load file.')
            messagebox.showerror('G-code load error',str(exc),parent=self)
            return
        finally:
            self.configure(cursor='')
        self.model = model
        self.filename.configure(text=model.filename)
        self.plot.set_model(model)
        self.toolbar.update()
        self.toolbar.push_current()
        self.syncing=True
        self.slider.configure(from_=1,to=len(model.layers))
        self.layer_entry.configure(from_=1,to=len(model.layers))
        self.syncing=False
        self._enable(True)
        self.select_layer(0)

    def slider_changed(self,value):
        if not self.syncing and self.model:
            self.select_layer(round(float(value))-1)

    def entry_changed(self,event=None):
        if not self.model or self.syncing: return
        try: self.select_layer(int(self.layer_entry.get())-1)
        except ValueError: self.layer_entry.set(str(self.index+1))

    def select_layer(self,index):
        if not self.model: return
        index=max(0,min(len(self.model.layers)-1,int(index)))
        self.index=index
        self.syncing=True
        try:
            self.slider.set(index+1)
            self.layer_entry.set(str(index+1))
        finally: self.syncing=False
        layer=self.model.layers[index]
        self.layer_label.configure(text=f'Layer {index+1} / {len(self.model.layers)}    |    Z = {layer.z:.3f} mm')
        self.prev.state(['disabled'] if index==0 else ['!disabled'])
        self.next.state(['disabled'] if index==len(self.model.layers)-1 else ['!disabled'])
        self.plot.show_layer(index,{k:v.get() for k,v in self.visible.items()})
        lines=[f'{layer.segment_count:,} extrusion segments', '', 'Features in this layer:']
        lines += [f'{role}: {len(paths):,}' for role,paths in layer.paths.items()]
        if self.model.printer: lines += ['',self.model.printer]
        self.details.configure(text='\n'.join(lines))
        self.status.configure(text=' | '.join(self.model.warnings) if self.model.warnings else 'Ready  |  Top-down XY view  |  Distances in millimeters')

    def fit(self,bed=False):
        if self.model:
            self.plot.fit(bed)
            self.canvas.draw_idle()
            self.toolbar.push_current()


if __name__ == '__main__':
    GCodeViewer(sys.argv[1] if len(sys.argv)>1 else None).mainloop()
