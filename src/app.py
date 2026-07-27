"""
Modern Notepad with Autofill - Main Application
A feature-rich, modern notepad with autofill capabilities
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import tkinter.font as tkFont
import os
import sys
import re

# Add parent directory to path to import modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from autofill_engine import AutofillEngine
from config import load_config, save_config, add_phrase, remove_phrase


class LineNumbers(tk.Canvas):
    """Custom line number widget"""
    
    def __init__(self, parent, text_widget, **kwargs):
        tk.Canvas.__init__(self, parent, **kwargs)
        self.text_widget = text_widget
        self.config(width=50, bg="#f0f0f0", highlightthickness=0)
        
    def redraw(self, *args):
        self.delete("all")
        i = self.text_widget.index("@0,0")
        
        while True:
            dline = self.text_widget.dlineinfo(i)
            if dline is None:
                break
            y = dline[1]
            linenum = str(i).split(".")[0]
            self.create_text(2, y, anchor="nw", text=linenum, font=("Courier", 9), fill="#666666")
            i = self.text_widget.index(i + "+1line")


class ModernNotepadApp:
    """Modern Notepad Application with Autofill"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Notepad Pro")
        self.root.geometry("1200x750")
        self.root.minsize(800, 600)
        
        # Load configuration
        self.config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config_files", "autofill_config.json")
        os.makedirs(os.path.dirname(self.config_path), exist_ok=True)
        
        self.config = load_config()
        self.autofill_engine = AutofillEngine(
            self.config.get("autofill_symbol_open", "[AUTO:"),
            self.config.get("autofill_symbol_close", "]"),
            self.config.get("phrases", {})
        )
        
        # State variables
        self.current_file = None
        self.is_modified = False
        self.theme = self.config.get("theme", "light")
        self.show_line_numbers = True
        self.recent_files = self.config.get("recent_files", [])
        self.current_font_size = 11
        
        # Create styles
        self.setup_styles()
        
        # Create GUI
        self.create_menubar()
        self.create_toolbar()
        self.create_main_editor()
        self.create_statusbar()
        
        # Bind events
        self.root.bind("<Control-n>", lambda e: self.new_file())
        self.root.bind("<Control-o>", lambda e: self.open_file())
        self.root.bind("<Control-s>", lambda e: self.save_file())
        self.root.bind("<Control-e>", lambda e: self.process_autofill())
        self.root.bind("<Control-h>", lambda e: self.open_find_replace())
        self.root.bind("<Control-f>", lambda e: self.open_find_replace())
        self.root.bind("<Control-plus>", lambda e: self.zoom_in())
        self.root.bind("<Control-minus>", lambda e: self.zoom_out())
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # Update title
        self.update_title()
    
    def setup_styles(self):
        """Setup modern styles"""
        style = ttk.Style()
        style.theme_use('clam')
    
    def create_menubar(self):
        """Create modern menu bar"""
        menubar = tk.Menu(self.root, bg="#f0f0f0", fg="black", relief=tk.FLAT)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="📄 File", menu=file_menu)
        file_menu.add_command(label="New", command=self.new_file, accelerator="Ctrl+N")
        file_menu.add_command(label="Open", command=self.open_file, accelerator="Ctrl+O")
        file_menu.add_command(label="Save", command=self.save_file, accelerator="Ctrl+S")
        file_menu.add_command(label="Save As", command=self.save_as_file)
        file_menu.add_separator()
        
        self.recent_menu = tk.Menu(file_menu, tearoff=0)
        file_menu.add_cascade(label="Recent Files", menu=self.recent_menu)
        self.update_recent_menu()
        
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.on_closing, accelerator="Alt+F4")
        
        # Edit menu
        edit_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="✏️ Edit", menu=edit_menu)
        edit_menu.add_command(label="Undo", command=lambda: self.text_editor.edit_undo(), accelerator="Ctrl+Z")
        edit_menu.add_command(label="Redo", command=lambda: self.text_editor.edit_redo(), accelerator="Ctrl+Y")
        edit_menu.add_separator()
        edit_menu.add_command(label="Cut", command=self.cut_text, accelerator="Ctrl+X")
        edit_menu.add_command(label="Copy", command=self.copy_text, accelerator="Ctrl+C")
        edit_menu.add_command(label="Paste", command=self.paste_text, accelerator="Ctrl+V")
        edit_menu.add_separator()
        edit_menu.add_command(label="Find & Replace", command=self.open_find_replace, accelerator="Ctrl+H")
        edit_menu.add_command(label="Select All", command=self.select_all, accelerator="Ctrl+A")
        
        # View menu
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="👁️ View", menu=view_menu)
        view_menu.add_command(label="Toggle Line Numbers", command=self.toggle_line_numbers)
        view_menu.add_separator()
        view_menu.add_command(label="Zoom In", command=self.zoom_in, accelerator="Ctrl++")
        view_menu.add_command(label="Zoom Out", command=self.zoom_out, accelerator="Ctrl+-")
        view_menu.add_command(label="Reset Zoom", command=self.reset_zoom)
        
        # Autofill menu
        autofill_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="⚡ Autofill", menu=autofill_menu)
        autofill_menu.add_command(label="Process Autofill", command=self.process_autofill, accelerator="Ctrl+E")
        autofill_menu.add_separator()
        autofill_menu.add_command(label="Manage Phrases", command=self.open_phrase_manager)
        autofill_menu.add_command(label="Settings", command=self.open_settings)
        
        # Tools menu
        tools_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="🔧 Tools", menu=tools_menu)
        tools_menu.add_command(label="Word Count", command=self.show_word_count)
        tools_menu.add_command(label="Statistics", command=self.show_statistics)
        tools_menu.add_separator()
        tools_menu.add_command(label="Convert to UPPERCASE", command=self.to_uppercase)
        tools_menu.add_command(label="Convert to lowercase", command=self.to_lowercase)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="❓ Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)
        help_menu.add_command(label="Autofill Guide", command=self.show_autofill_help)
    
    def create_toolbar(self):
        """Create modern toolbar"""
        toolbar = ttk.Frame(self.root, relief=tk.FLAT, height=50)
        toolbar.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)
        
        # Create buttons
        buttons = [
            ("📁 New", self.new_file),
            ("📂 Open", self.open_file),
            ("💾 Save", self.save_file),
            ("", None),
            ("🔍 Find", self.open_find_replace),
            ("⚡ Autofill", self.process_autofill),
            ("📊 Stats", self.show_word_count),
            ("", None),
            ("⚙️ Settings", self.open_settings),
        ]
        
        for text, command in buttons:
            if command is None:
                ttk.Separator(toolbar, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=5)
            else:
                btn = ttk.Button(toolbar, text=text, command=command, width=12)
                btn.pack(side=tk.LEFT, padx=2)
    
    def create_main_editor(self):
        """Create main text editor"""
        editor_frame = ttk.Frame(self.root)
        editor_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        text_frame = tk.Frame(editor_frame)
        text_frame.pack(fill=tk.BOTH, expand=True)
        
        # Line numbers
        self.line_numbers = LineNumbers(text_frame, None, height=600)
        self.line_numbers.pack(side=tk.LEFT, fill=tk.Y)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(text_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Text editor with modern appearance
        self.text_editor = tk.Text(
            text_frame,
            wrap=tk.WORD,
            font=("Consolas", self.current_font_size),
            undo=True,
            maxundo=-1,
            bg="#ffffff",
            fg="#000000",
            insertbackground="#0078d4",
            selectbackground="#0078d4",
            selectforeground="#ffffff",
            relief=tk.FLAT,
            borderwidth=1,
            highlightthickness=0
        )
        self.text_editor.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        scrollbar.config(command=self.text_editor.yview)
        self.text_editor.config(yscrollcommand=scrollbar.set)
        
        self.line_numbers.text_widget = self.text_editor
        self.text_editor.bind("<KeyRelease>", self.on_text_change)
        self.text_editor.bind("<MouseWheel>", self.on_text_change)
    
    def create_statusbar(self):
        """Create modern status bar"""
        self.statusbar_frame = ttk.Frame(self.root, relief=tk.SUNKEN)
        self.statusbar_frame.pack(side=tk.BOTTOM, fill=tk.X)
        
        self.status_label = ttk.Label(self.statusbar_frame, text="Ready | Line 1, Col 1")
        self.status_label.pack(side=tk.LEFT, padx=10, pady=5)
        
        self.file_info_label = ttk.Label(self.statusbar_frame, text="")
        self.file_info_label.pack(side=tk.LEFT, padx=10, pady=5)
        
        self.encoding_label = ttk.Label(self.statusbar_frame, text="UTF-8 | CRLF")
        self.encoding_label.pack(side=tk.RIGHT, padx=10, pady=5)
    
    def on_text_change(self, event=None):
        """Handle text changes"""
        if not self.is_modified:
            self.is_modified = True
            self.update_title()
        
        self.line_numbers.redraw()
        self.update_status()
    
    def update_status(self):
        """Update status bar"""
        try:
            position = self.text_editor.index(tk.INSERT)
            line, col = position.split(".")
            
            text = self.text_editor.get(1.0, tk.END)
            words = len(text.split())
            chars = len(text) - 1
            
            self.status_label.config(
                text=f"Ready | Line {line}, Col {col} | Words: {words} | Chars: {chars}"
            )
        except:
            pass
    
    def update_title(self):
        """Update window title"""
        title = "Notepad Pro"
        if self.current_file:
            title = f"{os.path.basename(self.current_file)} - {title}"
        if self.is_modified:
            title = "* " + title
        self.root.title(title)
    
    def new_file(self):
        """Create new file"""
        if self.is_modified:
            response = messagebox.askyesnocancel("Unsaved Changes", "Save changes?")
            if response is True:
                self.save_file()
            elif response is None:
                return
        
        self.text_editor.delete(1.0, tk.END)
        self.current_file = None
        self.is_modified = False
        self.update_title()
        self.line_numbers.redraw()
    
    def open_file(self):
        """Open file"""
        file_path = filedialog.askopenfilename(
            filetypes=[("Text files", "*.txt"), ("All files", "*.*"), ("Python", "*.py"), ("Markdown", "*.md")]
        )
        
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                self.text_editor.delete(1.0, tk.END)
                self.text_editor.insert(1.0, content)
                self.current_file = file_path
                self.is_modified = False
                self.update_title()
                self.line_numbers.redraw()
                self.add_to_recent(file_path)
            except Exception as e:
                messagebox.showerror("Error", f"Could not open file: {e}")
    
    def save_file(self):
        """Save current file"""
        if self.current_file is None:
            self.save_as_file()
        else:
            try:
                content = self.text_editor.get(1.0, tk.END)
                with open(self.current_file, 'w', encoding='utf-8') as f:
                    f.write(content)
                
                self.is_modified = False
                self.update_title()
                messagebox.showinfo("Success", "File saved!")
            except Exception as e:
                messagebox.showerror("Error", f"Could not save: {e}")
    
    def save_as_file(self):
        """Save as new file"""
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*"), ("Python", "*.py"), ("Markdown", "*.md")]
        )
        
        if file_path:
            self.current_file = file_path
            self.save_file()
            self.add_to_recent(file_path)
    
    def add_to_recent(self, file_path):
        """Add to recent files"""
        if file_path in self.recent_files:
            self.recent_files.remove(file_path)
        self.recent_files.insert(0, file_path)
        self.recent_files = self.recent_files[:10]
        self.update_recent_menu()
        
        self.config["recent_files"] = self.recent_files
        save_config(self.config)
    
    def update_recent_menu(self):
        """Update recent files menu"""
        self.recent_menu.delete(0, tk.END)
        if self.recent_files:
            for file_path in self.recent_files:
                if os.path.exists(file_path):
                    self.recent_menu.add_command(
                        label=os.path.basename(file_path),
                        command=lambda f=file_path: self.open_recent(f)
                    )
        else:
            self.recent_menu.add_command(label="No recent files")
    
    def open_recent(self, file_path):
        """Open recent file"""
        if self.is_modified:
            if messagebox.askyesno("Unsaved Changes", "Save first?"):
                self.save_file()
        self.current_file = file_path
        self.open_file()
    
    def cut_text(self):
        """Cut"""
        self.text_editor.event_generate("<<Cut>>")
    
    def copy_text(self):
        """Copy"""
        self.text_editor.event_generate("<<Copy>>")
    
    def paste_text(self):
        """Paste"""
        self.text_editor.event_generate("<<Paste>>")
    
    def select_all(self):
        """Select all text"""
        self.text_editor.tag_add(tk.SEL, "1.0", tk.END)
        self.text_editor.event_generate("<<Copy>>")
    
    def open_find_replace(self, event=None):
        """Open find & replace"""
        FindReplaceWindow(self.root, self.text_editor)
    
    def process_autofill(self):
        """Process autofill"""
        content = self.text_editor.get(1.0, tk.END)
        processed_content, count = self.autofill_engine.process_autofill(content)
        
        self.text_editor.delete(1.0, tk.END)
        self.text_editor.insert(1.0, processed_content)
        
        self.is_modified = True
        self.update_title()
        messagebox.showinfo("Autofill", f"Made {count} replacements!")
    
    def open_phrase_manager(self):
        """Open phrase manager"""
        PhraseManagerWindow(self.root, self.config, self.autofill_engine, self.update_autofill_config)
    
    def update_autofill_config(self):
        """Update autofill config"""
        self.autofill_engine.update_config(
            self.config.get("autofill_symbol_open", "[AUTO:"),
            self.config.get("autofill_symbol_close", "]"),
            self.config.get("phrases", {})
        )
    
    def open_settings(self):
        """Open settings"""
        SettingsWindow(self.root, self.config, self.update_autofill_config)
    
    def toggle_line_numbers(self):
        """Toggle line numbers"""
        self.show_line_numbers = not self.show_line_numbers
        if self.show_line_numbers:
            self.line_numbers.pack(side=tk.LEFT, fill=tk.Y)
        else:
            self.line_numbers.pack_forget()
    
    def zoom_in(self):
        """Zoom in"""
        self.current_font_size += 2
        font = tkFont.Font(font=("Consolas", self.current_font_size))
        self.text_editor.config(font=font)
    
    def zoom_out(self):
        """Zoom out"""
        if self.current_font_size > 8:
            self.current_font_size -= 2
            font = tkFont.Font(font=("Consolas", self.current_font_size))
            self.text_editor.config(font=font)
    
    def reset_zoom(self):
        """Reset zoom"""
        self.current_font_size = 11
        font = tkFont.Font(font=("Consolas", self.current_font_size))
        self.text_editor.config(font=font)
    
    def show_word_count(self):
        """Show word count"""
        text = self.text_editor.get(1.0, tk.END)
        
        words = len(text.split())
        characters = len(text) - 1
        lines = len(text.split('\n')) - 1
        paragraphs = len([p for p in text.split('\n\n') if p.strip()])
        
        messagebox.showinfo(
            "Word Count",
            f"Words: {words}\n"
            f"Characters: {characters}\n"
            f"Lines: {lines}\n"
            f"Paragraphs: {paragraphs}"
        )
    
    def show_statistics(self):
        """Show statistics"""
        text = self.text_editor.get(1.0, tk.END)
        
        words = len(text.split())
        characters = len(text) - 1
        lines = len(text.split('\n')) - 1
        avg_word_length = characters / words if words > 0 else 0
        
        messagebox.showinfo(
            "Statistics",
            f"Characters: {characters}\n"
            f"Words: {words}\n"
            f"Lines: {lines}\n"
            f"Avg Word Length: {avg_word_length:.1f}\n"
            f"Avg Words/Line: {words/lines if lines > 0 else 0:.1f}"
        )
    
    def to_uppercase(self):
        """Convert to uppercase"""
        try:
            start = self.text_editor.index(tk.SEL_FIRST)
            end = self.text_editor.index(tk.SEL_LAST)
            text = self.text_editor.get(start, end)
            self.text_editor.delete(start, end)
            self.text_editor.insert(start, text.upper())
        except:
            messagebox.showwarning("Warning", "Select text first")
    
    def to_lowercase(self):
        """Convert to lowercase"""
        try:
            start = self.text_editor.index(tk.SEL_FIRST)
            end = self.text_editor.index(tk.SEL_LAST)
            text = self.text_editor.get(start, end)
            self.text_editor.delete(start, end)
            self.text_editor.insert(start, text.lower())
        except:
            messagebox.showwarning("Warning", "Select text first")
    
    def show_about(self):
        """Show about"""
        messagebox.showinfo(
            "About Notepad Pro",
            "Notepad Pro v2.0\n\n"
            "Modern Editor with Autofill\n\n"
            "Features:\n"
            "• Line numbers\n"
            "• Find & Replace\n"
            "• Word count\n"
            "• Recent files\n"
            "• Autofill phrases\n"
            "• Text formatting\n\n"
            "© 2026"
        )
    
    def show_autofill_help(self):
        """Show autofill help"""
        messagebox.showinfo(
            "Autofill Guide",
            "How to Use Autofill:\n\n"
            "1. Type patterns: [AUTO:key]\n"
            "2. Example: [AUTO:email]\n"
            "3. Press Ctrl+E to process\n"
            "4. Manage phrases in Tools > Manage\n"
            "5. Customize symbols in Tools > Settings"
        )
    
    def on_closing(self):
        """Handle closing"""
        if self.is_modified:
            response = messagebox.askyesnocancel("Exit", "Save changes?")
            if response is True:
                self.save_file()
            elif response is None:
                return
        
        self.root.destroy()


class FindReplaceWindow:
    """Find & Replace dialog"""
    
    def __init__(self, parent, text_widget):
        self.text_widget = text_widget
        self.window = tk.Toplevel(parent)
        self.window.title("Find & Replace")
        self.window.geometry("450x200")
        self.window.resizable(False, False)
        
        self.create_widgets()
    
    def create_widgets(self):
        """Create widgets"""
        frame = ttk.Frame(self.window, padding=15)
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Find:", font=("Arial", 10)).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.find_entry = ttk.Entry(frame, width=45)
        self.find_entry.grid(row=0, column=1, sticky=tk.EW, padx=10, pady=5)
        
        ttk.Label(frame, text="Replace:", font=("Arial", 10)).grid(row=1, column=0, sticky=tk.W, pady=5)
        self.replace_entry = ttk.Entry(frame, width=45)
        self.replace_entry.grid(row=1, column=1, sticky=tk.EW, padx=10, pady=5)
        
        self.case_var = tk.BooleanVar()
        ttk.Checkbutton(frame, text="Match case", variable=self.case_var).grid(row=2, column=0, columnspan=2, sticky=tk.W, pady=5)
        
        button_frame = ttk.Frame(frame)
        button_frame.grid(row=3, column=0, columnspan=2, sticky=tk.EW, pady=20)
        
        ttk.Button(button_frame, text="Find All", command=self.find_all).pack(side=tk.LEFT, padx=2)
        ttk.Button(button_frame, text="Replace", command=self.replace_one).pack(side=tk.LEFT, padx=2)
        ttk.Button(button_frame, text="Replace All", command=self.replace_all).pack(side=tk.LEFT, padx=2)
        ttk.Button(button_frame, text="Close", command=self.window.destroy).pack(side=tk.RIGHT, padx=2)
        
        frame.columnconfigure(1, weight=1)
    
    def find_all(self):
        """Find all"""
        search_text = self.find_entry.get()
        if not search_text:
            messagebox.showwarning("Warning", "Enter text to find")
            return
        
        content = self.text_widget.get(1.0, tk.END)
        count = content.count(search_text)
        messagebox.showinfo("Find", f"Found {count} matches")
    
    def replace_one(self):
        """Replace one"""
        search_text = self.find_entry.get()
        replace_text = self.replace_entry.get()
        
        if not search_text:
            messagebox.showwarning("Warning", "Enter text to find")
            return
        
        try:
            start_pos = self.text_widget.search(search_text, self.text_widget.index(tk.INSERT))
            if start_pos:
                end_pos = f"{start_pos}+{len(search_text)}c"
                self.text_widget.delete(start_pos, end_pos)
                self.text_widget.insert(start_pos, replace_text)
        except:
            messagebox.showinfo("Info", "No more matches")
    
    def replace_all(self):
        """Replace all"""
        search_text = self.find_entry.get()
        replace_text = self.replace_entry.get()
        
        if not search_text:
            messagebox.showwarning("Warning", "Enter text to find")
            return
        
        content = self.text_widget.get(1.0, tk.END)
        new_content = content.replace(search_text, replace_text)
        count = len(re.findall(re.escape(search_text), content))
        
        self.text_widget.delete(1.0, tk.END)
        self.text_widget.insert(1.0, new_content)
        messagebox.showinfo("Replace", f"Replaced {count} matches")


class PhraseManagerWindow:
    """Phrase manager"""
    
    def __init__(self, parent, config, engine, update_callback):
        self.config = config
        self.engine = engine
        self.update_callback = update_callback
        
        self.window = tk.Toplevel(parent)
        self.window.title("Manage Autofill Phrases")
        self.window.geometry("500x400")
        
        self.create_widgets()
        self.refresh_list()
    
    def create_widgets(self):
        """Create widgets"""
        list_frame = ttk.LabelFrame(self.window, text="Your Phrases", padding=10)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.phrase_list = tk.Listbox(list_frame, yscrollcommand=scrollbar.set, font=("Arial", 10))
        self.phrase_list.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.phrase_list.yview)
        
        details_frame = ttk.LabelFrame(self.window, text="Add / Edit", padding=10)
        details_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(details_frame, text="Key:").grid(row=0, column=0, sticky=tk.W)
        self.key_entry = ttk.Entry(details_frame, width=30)
        self.key_entry.grid(row=0, column=1, sticky=tk.EW, padx=10)
        
        ttk.Label(details_frame, text="Value:").grid(row=1, column=0, sticky=tk.W)
        self.value_entry = ttk.Entry(details_frame, width=30)
        self.value_entry.grid(row=1, column=1, sticky=tk.EW, padx=10)
        
        details_frame.columnconfigure(1, weight=1)
        
        button_frame = ttk.Frame(self.window)
        button_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Button(button_frame, text="Add/Update", command=self.add_phrase).pack(side=tk.LEFT, padx=2)
        ttk.Button(button_frame, text="Delete", command=self.delete_phrase).pack(side=tk.LEFT, padx=2)
        ttk.Button(button_frame, text="Load", command=self.load_selected).pack(side=tk.LEFT, padx=2)
        ttk.Button(button_frame, text="Close", command=self.window.destroy).pack(side=tk.RIGHT, padx=2)
    
    def refresh_list(self):
        """Refresh list"""
        self.phrase_list.delete(0, tk.END)
        phrases = self.config.get("phrases", {})
        for key in sorted(phrases.keys()):
            self.phrase_list.insert(tk.END, f"{key}: {phrases[key]}")
    
    def load_selected(self):
        """Load selected"""
        selection = self.phrase_list.curselection()
        if selection:
            phrases = sorted(self.config.get("phrases", {}).keys())
            key = phrases[selection[0]]
            value = self.config["phrases"][key]
            
            self.key_entry.delete(0, tk.END)
            self.key_entry.insert(0, key)
            self.value_entry.delete(0, tk.END)
            self.value_entry.insert(0, value)
    
    def add_phrase(self):
        """Add phrase"""
        key = self.key_entry.get().strip()
        value = self.value_entry.get()
        
        if not key:
            messagebox.showwarning("Warning", "Enter a key")
            return
        
        add_phrase(key, value, self.config)
        save_config(self.config)
        self.engine.phrases = self.config.get("phrases", {})
        
        self.key_entry.delete(0, tk.END)
        self.value_entry.delete(0, tk.END)
        self.refresh_list()
        messagebox.showinfo("Success", f"'{key}' saved!")
    
    def delete_phrase(self):
        """Delete phrase"""
        selection = self.phrase_list.curselection()
        if selection:
            phrases = sorted(self.config.get("phrases", {}).keys())
            key = phrases[selection[0]]
            
            if messagebox.askyesno("Confirm", f"Delete '{key}'?"):
                remove_phrase(key, self.config)
                save_config(self.config)
                self.engine.phrases = self.config.get("phrases", {})
                self.refresh_list()


class SettingsWindow:
    """Settings"""
    
    def __init__(self, parent, config, update_callback):
        self.config = config
        self.update_callback = update_callback
        
        self.window = tk.Toplevel(parent)
        self.window.title("Settings")
        self.window.geometry("400x250")
        
        self.create_widgets()
    
    def create_widgets(self):
        """Create widgets"""
        frame = ttk.Frame(self.window, padding=20)
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Autofill Symbols", font=("Arial", 11, "bold")).pack(anchor=tk.W, pady=(0, 15))
        
        ttk.Label(frame, text="Opening Symbol:").grid(row=0, column=0, sticky=tk.W, pady=10)
        self.open_entry = ttk.Entry(frame, width=20)
        self.open_entry.grid(row=0, column=1, sticky=tk.EW, padx=10, pady=10)
        self.open_entry.insert(0, self.config.get("autofill_symbol_open", "[AUTO:"))
        
        ttk.Label(frame, text="Closing Symbol:").grid(row=1, column=0, sticky=tk.W, pady=10)
        self.close_entry = ttk.Entry(frame, width=20)
        self.close_entry.grid(row=1, column=1, sticky=tk.EW, padx=10, pady=10)
        self.close_entry.insert(0, self.config.get("autofill_symbol_close", "]"))
        
        frame.columnconfigure(1, weight=1)
        
        button_frame = ttk.Frame(frame)
        button_frame.grid(row=3, column=0, columnspan=2, sticky=tk.EW, pady=20)
        
        ttk.Button(button_frame, text="Save", command=self.save_settings).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Cancel", command=self.window.destroy).pack(side=tk.RIGHT, padx=5)
    
    def save_settings(self):
        """Save settings"""
        self.config["autofill_symbol_open"] = self.open_entry.get()
        self.config["autofill_symbol_close"] = self.close_entry.get()
        
        if save_config(self.config):
            self.update_callback()
            messagebox.showinfo("Success", "Settings saved!")
            self.window.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = ModernNotepadApp(root)
    root.mainloop()
