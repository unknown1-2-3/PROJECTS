# Notepad Pro - Modern Notepad with Autofill

## 🎉 New Modern Version!

Your Notepad app has been completely redesigned with:

✨ **Modern UI** - Clean, professional interface  
📝 **Line Numbers** - Track your lines  
🔍 **Find & Replace** - Advanced search  
📊 **Statistics** - Word count, characters, paragraphs  
⚡ **Autofill** - Smart phrase replacement  
💾 **Recent Files** - Quick access to recent documents  
🔤 **Text Tools** - Uppercase/lowercase conversion  
🎯 **Zoom** - Resize text with Ctrl++ and Ctrl+-  

---

## 🚀 Quick Start

### Run the Modern App

**Option 1: Direct Executable (Recommended)**
```
Double-click: i:\VS CODE\Notepad_App\dist\Notepad_Pro.exe
```

**Option 2: From Python**
```
python i:\VS CODE\Notepad_App\main.py
```

---

## 📁 New Folder Structure

```
Notepad_App/
├── dist/
│   ├── Notepad_Pro.exe          ← NEW MODERN VERSION (USE THIS!)
│   └── Notepad_Autofill.exe     ← Old version (optional)
├── src/
│   ├── main.py                  ← Modern app source
│   ├── autofill_engine.py       ← Autofill logic
│   └── config.py                ← Configuration
├── config_files/
│   └── autofill_config.json     ← Your settings & phrases
├── docs/
│   ├── README.md                ← Full documentation
│   ├── DEVELOPMENT.md           ← Developer guide
│   └── EXAMPLE.txt              ← Usage examples
└── main.py                      ← Launcher script
```

---

## ✨ Modern Features

### Line Numbers
- Left sidebar shows line numbers
- Automatically updates as you type
- Toggle with: **View → Toggle Line Numbers**

### Find & Replace
- **Keyboard:** Ctrl+H or Ctrl+F
- **Menu:** Edit → Find & Replace
- Find all occurrences
- Replace one or all
- Match case option

### Statistics
- **Word Count:** Tools → Word Count
- **Statistics:** Tools → Statistics
- Shows: Characters, Words, Lines, Paragraphs
- Real-time updates in status bar

### Recent Files
- **Menu:** File → Recent Files
- Quick access to last 10 files
- Auto-saves as you open files

### Text Tools
- **Convert to UPPERCASE:** Tools → Convert to UPPERCASE
- **Convert to lowercase:** Tools → Convert to lowercase
- Select text first, then use the tool

### Zoom
- **Zoom In:** Ctrl++ (Ctrl and Plus)
- **Zoom Out:** Ctrl+- (Ctrl and Minus)
- **Reset Zoom:** View → Reset Zoom

---

## ⚡ Autofill Features (KEPT!)

Your autofill feature is fully integrated:

### How to Use
1. Write patterns: `[AUTO:email]`
2. Press **Ctrl+E** or **Autofill → Process Autofill**
3. All patterns are replaced!

### Manage Phrases
- **Menu:** Autofill → Manage Phrases
- Add new phrases
- Edit existing ones
- Delete phrases

### Customize Symbols
- **Menu:** Autofill → Settings
- Change opening symbol (default: `[AUTO:`)
- Change closing symbol (default: `]`)
- Example: Use `/* AUTO: */` or `{{key}}`

---

## ⌨️ All Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| Ctrl+N   | New file |
| Ctrl+O   | Open file |
| Ctrl+S   | Save file |
| Ctrl+E   | Process autofill |
| Ctrl+H   | Find & Replace |
| Ctrl+F   | Find & Replace |
| Ctrl+A   | Select all |
| Ctrl+Z   | Undo |
| Ctrl+Y   | Redo |
| Ctrl+X   | Cut |
| Ctrl+C   | Copy |
| Ctrl+V   | Paste |
| Ctrl++   | Zoom in |
| Ctrl+-   | Zoom out |

---

## 📝 Menu Overview

### 📄 File Menu
- New, Open, Save, Save As
- Recent Files (quick access)
- Exit

### ✏️ Edit Menu
- Undo, Redo
- Cut, Copy, Paste
- Find & Replace
- Select All

### 👁️ View Menu
- Toggle Line Numbers
- Zoom In / Zoom Out
- Reset Zoom

### ⚡ Autofill Menu
- Process Autofill
- Manage Phrases
- Settings

### 🔧 Tools Menu
- Word Count
- Statistics
- Convert to UPPERCASE
- Convert to lowercase

### ❓ Help Menu
- About
- Autofill Guide

---

## 🔧 Configuration

Configuration file location:
```
i:\VS CODE\Notepad_App\config_files\autofill_config.json
```

Contains:
- Autofill symbols
- Your phrases
- Recent files list
- Theme setting

### Default Phrases
- `[AUTO:email]` → your.email@example.com
- `[AUTO:phone]` → +1-555-0123
- `[AUTO:date]` → 2026-07-27
- `[AUTO:name]` → Your Name
- `[AUTO:address]` → 123 Main Street, City, State 12345

---

## 📂 Files & Folders

| Item | Purpose |
|------|---------|
| `dist/Notepad_Pro.exe` | 🎯 NEW MODERN EXE |
| `dist/Notepad_Autofill.exe` | Old version |
| `src/main.py` | Modern app code |
| `src/autofill_engine.py` | Autofill logic |
| `src/config.py` | Config management |
| `config_files/autofill_config.json` | Settings & phrases |
| `docs/` | Documentation |

---

## 🎯 What's New vs Old Version

| Feature | Old | New |
|---------|-----|-----|
| Line Numbers | ❌ | ✅ |
| Find & Replace | ❌ | ✅ |
| Recent Files | ❌ | ✅ |
| Word Count | ✅ | ✅ (Better) |
| Modern UI | ❌ | ✅ |
| Zoom | ❌ | ✅ |
| Text Tools | ❌ | ✅ |
| Status Bar | ✅ | ✅ (Better) |
| Autofill | ✅ | ✅ |
| Phrase Manager | ✅ | ✅ |

---

## 🐛 Smart App Control (Bypass)

If you see "Windows protected your PC":
1. Click **"More info"**
2. Click **"Run anyway"**
3. Windows remembers the choice

---

## 📚 Documentation

- **Full Guide:** `docs/README.md`
- **Examples:** `docs/EXAMPLE.txt`
- **Developer:** `docs/DEVELOPMENT.md`

---

## 🎊 Ready to Go!

**Start using the modern Notepad Pro now:**

```
Double-click: dist/Notepad_Pro.exe
```

Enjoy your upgraded notepad! 🚀
