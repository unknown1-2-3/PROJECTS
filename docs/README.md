# Notepad with Autofill Feature

A customizable notepad application with an intelligent autofill feature that replaces patterns within specific symbols.

## Features

✅ **Full Text Editor** - Create, edit, open, and save text files
✅ **Autofill Feature** - Replace patterns like `[AUTO:email]` with predefined values
✅ **Customizable Symbols** - Change autofill opening/closing symbols
✅ **Phrase Management** - Add, edit, and remove autofill phrases
✅ **Easy Configuration** - JSON-based config for easy customization
✅ **Extensible Code** - Well-organized modular structure for adding features

## File Structure

```
Notepad_App/
├── main.py                 # Main application (GUI)
├── config.py              # Configuration management
├── autofill_engine.py     # Autofill processing engine
├── autofill_config.json   # Configuration file (auto-generated)
└── README.md              # This file
```

## How to Use

### Running the App

```bash
python main.py
```

### Using Autofill

1. **Write patterns in your text** using the format:
   ```
   My email is [AUTO:email]
   Call me at [AUTO:phone]
   My name is [AUTO:name]
   ```

2. **Trigger autofill** by:
   - Menu: Autofill → Process Autofill
   - Keyboard: `Ctrl+E`
   - Toolbar: Click "Autofill" button

3. **All patterns get replaced** with their corresponding values:
   ```
   My email is your.email@example.com
   Call me at +1-555-0123
   My name is Your Name
   ```

### Managing Phrases

1. Go to **Autofill → Manage Phrases**
2. View all available phrases
3. Add new phrase:
   - Enter Key (e.g., "company")
   - Enter Value (e.g., "ACME Corp")
   - Click "Add/Update"
4. Delete phrases by selecting and clicking "Delete"

### Customizing Symbols

1. Go to **Autofill → Settings**
2. Change opening symbol (default: `[AUTO:`)
3. Change closing symbol (default: `]`)
4. See live preview of pattern format
5. Click "Save"

Example with custom symbols `/* AUTO: */`:
```
My email is /* AUTO: email */
```

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+N` | New file |
| `Ctrl+O` | Open file |
| `Ctrl+S` | Save file |
| `Ctrl+E` | Process autofill |
| `Ctrl+Z` | Undo |
| `Ctrl+Y` | Redo |
| `Ctrl+X` | Cut |
| `Ctrl+C` | Copy |
| `Ctrl+V` | Paste |

## Configuration File

The app auto-generates `autofill_config.json` with this structure:

```json
{
    "autofill_symbol_open": "[AUTO:",
    "autofill_symbol_close": "]",
    "phrases": {
        "email": "your.email@example.com",
        "phone": "+1-555-0123",
        "date": "2026-07-27",
        "name": "Your Name",
        "address": "123 Main Street, City, State 12345"
    }
}
```

Edit this file directly to:
- Add bulk phrases
- Change symbols
- Reset to defaults

## Modular Structure - Adding Features

The app is designed for easy extension:

### Adding a New Feature

1. **Create a new module** (e.g., `word_counter.py`):
   ```python
   class WordCounter:
       def count_words(self, text):
           return len(text.split())
   ```

2. **Import in main.py**:
   ```python
   from word_counter import WordCounter
   ```

3. **Add menu item**:
   ```python
   tools_menu = tk.Menu(menubar, tearoff=0)
   menubar.add_cascade(label="Tools", menu=tools_menu)
   tools_menu.add_command(label="Word Count", command=self.show_word_count)
   ```

### Available Hooks for Extension

- `autofill_engine.py` - Add new pattern types or processing rules
- `config.py` - Add new config sections
- `main.py` - Add menus, toolbars, and UI elements

## Default Phrases

The app comes with these default phrases:

| Key | Value |
|-----|-------|
| email | your.email@example.com |
| phone | +1-555-0123 |
| date | 2026-07-27 |
| name | Your Name |
| address | 123 Main Street, City, State 12345 |

## Requirements

- Python 3.6+
- tkinter (usually included with Python)
- No external dependencies needed!

## Troubleshooting

**Autofill not working?**
- Check symbols match in text (default: `[AUTO:key]`)
- Verify phrase key exists in Manage Phrases
- Make sure you press Ctrl+E or click Autofill button

**File not saving?**
- Check write permissions in directory
- Ensure filename is specified (use Save As)
- Check for error messages in status bar

**Config file errors?**
- Delete `autofill_config.json` to reset to defaults
- Ensure valid JSON format if editing manually
- Restart app after manual edits

## Future Enhancement Ideas

- [ ] Multi-file tabs support
- [ ] Search and replace
- [ ] Syntax highlighting for different file types
- [ ] Undo/Redo autofill
- [ ] Preview replacements before applying
- [ ] Cloud sync for phrases
- [ ] Dark theme
- [ ] Phrase categories/tags
- [ ] Regular expression support for patterns
- [ ] Keyboard shortcuts customization

## License

Free to use and modify!
