# Development Guide - Extending Notepad App

This guide shows how to add new features to the Notepad App while maintaining clean, modular code.

## Project Architecture

### Core Modules

1. **main.py** - GUI Application
   - `NotepadApp` class: Main application window
   - `PhraseManagerWindow` class: Phrase management UI
   - `SettingsWindow` class: Settings UI

2. **autofill_engine.py** - Autofill Processing
   - `AutofillEngine` class: Core autofill logic
   - Pattern matching and replacement

3. **config.py** - Configuration Management
   - Configuration file handling
   - Phrase CRUD operations

## Adding New Features

### Feature 1: Word Counter

**Step 1:** Create `tools.py`

```python
class TextAnalyzer:
    """Text analysis tools"""
    
    @staticmethod
    def count_words(text):
        return len(text.split())
    
    @staticmethod
    def count_characters(text):
        return len(text)
    
    @staticmethod
    def count_lines(text):
        return len(text.split('\n'))
```

**Step 2:** Update `main.py`

```python
from tools import TextAnalyzer

# In NotepadApp.__init__:
self.analyzer = TextAnalyzer()

# In create_menu(), add:
tools_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="Tools", menu=tools_menu)
tools_menu.add_command(label="Text Stats", command=self.show_text_stats)

# Add method:
def show_text_stats(self):
    text = self.text_editor.get(1.0, tk.END)
    words = self.analyzer.count_words(text)
    chars = self.analyzer.count_characters(text)
    lines = self.analyzer.count_lines(text)
    messagebox.showinfo("Text Statistics", 
        f"Words: {words}\nCharacters: {chars}\nLines: {lines}")
```

### Feature 2: Find and Replace

**Step 1:** Create `search.py`

```python
class SearchEngine:
    """Search and replace functionality"""
    
    @staticmethod
    def find_all(text, pattern, case_sensitive=True):
        """Find all occurrences"""
        if not case_sensitive:
            text = text.lower()
            pattern = pattern.lower()
        return [i for i in range(len(text)) if text.startswith(pattern, i)]
    
    @staticmethod
    def replace_all(text, find, replace, case_sensitive=True):
        """Replace all occurrences"""
        if case_sensitive:
            return text.replace(find, replace)
        # More complex case-insensitive replacement
        import re
        pattern = re.compile(re.escape(find), re.IGNORECASE)
        return pattern.sub(replace, text)
```

**Step 2:** Add to `main.py`

```python
from search import SearchEngine

# Create Find & Replace window method
def open_find_replace(self):
    FindReplaceWindow(self.root, self.text_editor)
```

### Feature 3: Custom Plugin System

**Step 1:** Create `plugins.py`

```python
class PluginInterface:
    """Base class for plugins"""
    
    def __init__(self, name, version):
        self.name = name
        self.version = version
    
    def execute(self, text):
        """Override this method in plugins"""
        raise NotImplementedError
    
    def get_info(self):
        return f"{self.name} v{self.version}"


class ToUppercasePlugin(PluginInterface):
    """Example plugin"""
    
    def __init__(self):
        super().__init__("To Uppercase", "1.0")
    
    def execute(self, text):
        return text.upper()
```

## Code Organization Best Practices

### 1. Keep Functions Small and Focused

❌ Bad:
```python
def process_everything(text):
    # 50 lines of code doing many things
    pass
```

✅ Good:
```python
def find_pattern(text, pattern):
    # 5 lines, one job
    pass

def replace_pattern(text, pattern, replacement):
    # 5 lines, one job
    pass
```

### 2. Use Type Hints

```python
def process_autofill(self, text: str) -> Tuple[str, int]:
    """Process autofill patterns
    
    Args:
        text: Input text to process
        
    Returns:
        Tuple of (processed_text, replacements_count)
    """
    pass
```

### 3. Document with Docstrings

```python
class AutofillEngine:
    """Manages autofill functionality
    
    Handles pattern detection and replacement within specified symbols.
    
    Attributes:
        open_symbol: Opening delimiter (e.g., "[AUTO:")
        close_symbol: Closing delimiter (e.g., "]")
        phrases: Dictionary of replaceable phrases
    """
    pass
```

### 4. Separate Concerns

- **UI Logic** → `main.py`
- **Business Logic** → Separate modules (`autofill_engine.py`, `tools.py`)
- **Configuration** → `config.py`
- **File I/O** → `config.py` (or create `file_manager.py`)

## Adding Configuration Options

### In config.py:

```python
DEFAULT_CONFIG = {
    "autofill_symbol_open": "[AUTO:",
    "autofill_symbol_close": "]",
    "phrases": {},
    "theme": "light",  # New option
    "auto_save": False,  # New option
    "recent_files": []  # New option
}
```

### In main.py:

```python
self.config = load_config()
self.theme = self.config.get("theme", "light")
self.auto_save = self.config.get("auto_save", False)
```

## Testing Your Extensions

Create `test_features.py`:

```python
import unittest
from autofill_engine import AutofillEngine

class TestAutofillEngine(unittest.TestCase):
    def setUp(self):
        self.engine = AutofillEngine("[AUTO:", "]", {"email": "test@example.com"})
    
    def test_find_patterns(self):
        text = "Email: [AUTO:email]"
        patterns = self.engine.find_autofill_patterns(text)
        self.assertEqual(len(patterns), 1)
        self.assertEqual(patterns[0]['key'], 'email')

if __name__ == '__main__':
    unittest.main()
```

## Common Patterns

### Adding a New Menu Item

```python
def create_menu(self):
    # Existing menu code...
    
    # New menu
    custom_menu = tk.Menu(menubar, tearoff=0)
    menubar.add_cascade(label="Custom", menu=custom_menu)
    custom_menu.add_command(label="Feature Name", command=self.feature_method)
```

### Creating a Dialog Window

```python
class CustomWindow:
    def __init__(self, parent):
        self.window = tk.Toplevel(parent)
        self.window.title("Custom Feature")
        self.window.geometry("400x300")
        self.create_widgets()
    
    def create_widgets(self):
        # Create your widgets here
        pass
```

### Accessing Text Editor Content

```python
# Get all text
text = self.text_editor.get(1.0, tk.END)

# Get selected text
try:
    text = self.text_editor.get(tk.SEL_FIRST, tk.SEL_LAST)
except tk.TclError:
    messagebox.showinfo("Info", "No text selected")

# Insert text at cursor
self.text_editor.insert(tk.INSERT, "Inserted text")

# Delete selected text
try:
    self.text_editor.delete(tk.SEL_FIRST, tk.SEL_LAST)
except tk.TclError:
    pass
```

## Common Issues and Solutions

### Issue: Changes not saving to config
**Solution:** Call `save_config()` after making changes:
```python
self.config["new_key"] = value
save_config(self.config)
```

### Issue: Autofill engine not recognizing new phrases
**Solution:** Update the engine after config changes:
```python
self.autofill_engine.update_config(
    self.config.get("autofill_symbol_open"),
    self.config.get("autofill_symbol_close"),
    self.config.get("phrases", {})
)
```

### Issue: GUI freezes during long operations
**Solution:** Use threading for heavy operations:
```python
import threading

def process_heavy_task(self):
    thread = threading.Thread(target=self._heavy_operation)
    thread.daemon = True
    thread.start()

def _heavy_operation(self):
    # Long-running code here
    self.root.after(0, self.update_gui)  # Update UI in main thread
```

## File Structure After Extensions

```
Notepad_App/
├── main.py                    # Main GUI
├── config.py                  # Configuration
├── autofill_engine.py         # Autofill logic
├── tools.py                   # Text analysis (NEW)
├── search.py                  # Find & replace (NEW)
├── plugins.py                 # Plugin system (NEW)
├── autofill_config.json       # Config file
├── test_features.py           # Unit tests (NEW)
├── README.md                  # Documentation
└── requirements.txt           # Dependencies
```

## Performance Tips

1. **Limit text processing**: Don't process entire document on every keystroke
2. **Use efficient regex**: Compile patterns once, reuse
3. **Cache results**: Store frequently accessed config
4. **Use generators**: For processing large files

## Security Considerations

1. **Validate user input**: Check phrases before using
2. **Sanitize patterns**: Escape special regex characters
3. **File permissions**: Check before saving files
4. **Config validation**: Verify JSON structure before loading

## Support for Future Enhancement

The current structure supports:
- ✅ New autofill patterns and symbols
- ✅ Additional text processing tools
- ✅ Configuration options
- ✅ UI elements (menus, dialogs, toolbars)
- ✅ Plugin architecture
- ✅ Multiple file types
- ✅ Cloud storage integration
- ✅ Keyboard shortcut customization

Happy coding! Feel free to extend this app with your own features.
