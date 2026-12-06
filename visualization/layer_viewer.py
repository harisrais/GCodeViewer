"""Matplotlib-based drawing. No Tkinter dependency; reusable for future modules."""
from matplotlib.figure import Figure
from matplotlib.collections import LineCollection
from core.data_models import FEATURES, PrintModel


class LayerPlot:
    def __init__(self):
        self.figure = Figure(figsize=(8,6), dpi=100, facecolor='#17212d')
        self.ax = self.figure.add_subplot(111)
        self.figure.subplots_adjust(left=.10,right=.97,bottom=.15,top=.93)
        self.ax.set_facecolor('#101822')
        self.ax.set_aspect('equal', adjustable='box')
        self.ax.tick_params(colors='#c4cfdd', labelsize=9)
        self.ax.xaxis.label.set_color('#c4cfdd')
        self.ax.yaxis.label.set_color('#c4cfdd')
        for spine in self.ax.spines.values(): spine.set_color('#45546a')
        self.ax.set_xlabel('X (mm)')
        self.ax.set_ylabel('Y (mm)')
        self.ax.grid(True, color='#344256', alpha=.60, linewidth=.55)
        self.ax.set_axisbelow(True)
        self.collections = {}
        for feature, color in FEATURES.items():
            lines = LineCollection([], colors=color, linewidths=1.4, antialiased=True, zorder=3)
            self.ax.add_collection(lines)
            self.collections[feature] = lines
        self.model = None
        self.ax.set_title('Open a G-code file to begin', color='#e4eaf3', fontsize=12)

    def set_model(self, model: PrintModel):
        self.model = model
        self.fit()

    def fit(self, bed=False):
        if not self.model:
            return
        b = self.model.bed_bounds if bed and self.model.bed_bounds else self.model.bounds
        x0,x1,y0,y1 = b
        pad = max(2., .035*max(x1-x0,y1-y0))
        self.ax.set_xlim(x0-pad,x1+pad)
        self.ax.set_ylim(y0-pad,y1+pad)

    def show_layer(self, index: int, visible=None):
        layer = self.model.layers[index]
        for role, collection in self.collections.items():
            collection.set_segments(layer.paths.get(role, []))
            collection.set_visible(visible is None or visible.get(role, True))
        self.ax.set_title(f'Layer {index+1} of {len(self.model.layers)}  |  Z = {layer.z:.3f} mm', color='#e4eaf3', fontsize=12)
        self.figure.canvas.draw_idle()

    def set_visible(self, role, visible):
        self.collections[role].set_visible(visible)
        self.figure.canvas.draw_idle()
