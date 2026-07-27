#!/usr/bin/env python3
import sys
import os
import tkinter as tk

# Add src directory to path
src_path = os.path.join(os.path.dirname(__file__), 'src')
sys.path.insert(0, src_path)

# Import from the app module (renamed to avoid naming conflict with this launcher)
import importlib.util
spec = importlib.util.spec_from_file_location("notepad_app", os.path.join(src_path, "app.py"))
notepad_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(notepad_module)
ModernNotepadApp = notepad_module.ModernNotepadApp

if __name__ == '__main__':
    root = tk.Tk()
    app = ModernNotepadApp(root)
    root.mainloop()
