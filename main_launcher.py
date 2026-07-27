#!/usr/bin/env python3
"""
Modern Notepad with Autofill - Main Launcher
Imports and runs the modern notepad from src/main.py
"""

import sys
import os
import tkinter as tk

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Import the modern app
from main import ModernNotepadApp

if __name__ == "__main__":
    root = tk.Tk()
    app = ModernNotepadApp(root)
    root.mainloop()
