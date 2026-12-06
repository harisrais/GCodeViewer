"""Run the standalone display prototype without a printer or G-code file."""
import tkinter as tk
from tkinter import ttk
from modules.research_panel import ResearchPanel


def main():
    root = tk.Tk()
    root.title('GCodeSecurityLab | Research interface preview')
    root.geometry('850x510')
    root.minsize(760, 490)
    style = ttk.Style(root)
    if 'clam' in style.theme_names():
        style.theme_use('clam')
    root.columnconfigure(0, weight=1)
    root.rowconfigure(1, weight=1)
    ttk.Label(root, text='GCodeSecurityLab', font=('TkDefaultFont', 16, 'bold'), padding=14).grid(row=0, column=0, sticky='w')
    content = ttk.Frame(root, padding=(14, 0, 14, 14))
    content.grid(row=1, column=0, sticky='nsew')
    content.columnconfigure(0, weight=1)
    content.rowconfigure(0, weight=1)
    viewer = ttk.LabelFrame(content, text='Existing viewer area (placeholder)', padding=16)
    viewer.grid(row=0, column=0, sticky='nsew', padx=(0, 12))
    viewer.columnconfigure(0, weight=1)
    viewer.rowconfigure(1, weight=1)
    ttk.Label(viewer, text='Input G-code: 5ObjPLA.gcode (example)', wraplength=320).grid(row=0, column=0, sticky='w')
    ttk.Label(viewer, text='Layer visualization belongs here\n\nStandalone frontend demonstration', anchor='center', justify='center', foreground='#666666').grid(row=1, column=0, sticky='nsew')
    panel = ResearchPanel(content)
    panel.grid(row=0, column=1, sticky='new')
    root.mainloop()


if __name__ == '__main__':
    main()
