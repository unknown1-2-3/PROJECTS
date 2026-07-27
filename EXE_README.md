# Notepad App - Executable Guide

## 📦 Your .EXE File is Ready!

Location: `dist/Notepad_Autofill.exe`

### Quick Start

**Double-click:** `Notepad_Autofill.exe` to run the app

### System Requirements
- Windows 7 or later
- No Python installation needed!
- ~50-80 MB disk space (includes Python runtime)

### What's Included

- ✅ Complete notepad application
- ✅ Autofill feature with configurable symbols
- ✅ Phrase management
- ✅ All settings and configuration
- ✅ File open/save functionality

### Create Desktop Shortcut (Optional)

**Right-click** `dist/Notepad_Autofill.exe` → "Send to" → "Desktop (create shortcut)"

Or manually:
1. Navigate to `dist` folder
2. Right-click `Notepad_Autofill.exe`
3. Select "Create shortcut"
4. Move shortcut to Desktop

### Portable Usage

The exe is standalone! You can:
- Copy it to any USB drive
- Run from any computer
- Keep in any folder
- No installation needed

### File Locations

When you run the app, it creates:
- `autofill_config.json` - Stores your phrases and settings
- Files you save - Go anywhere you choose

All configurations are saved in the same folder as the .exe file.

### Troubleshooting

**"Windows protected your PC" message?**
- Click "More info" → "Run anyway"
- Windows does this for unsigned executables (safe to ignore)

**App won't start?**
- Check your antivirus - it may be blocking it
- Try running as Administrator (right-click → Run as administrator)

**Settings not saving?**
- Check folder permissions
- Make sure you have write access to the exe folder

### Building a New .EXE (After Making Changes)

If you edit the Python code and want a new .exe:

1. Go to `Notepad_App` folder
2. Double-click `build_exe.bat` to rebuild

Or manually in PowerShell:
```powershell
cd "path\to\Notepad_App"
& 'C:/Users/jhonclark/AppData/Local/Python/pythoncore-3.14-64/python.exe' -m PyInstaller --onefile --windowed --name 'Notepad_Autofill' main.py
```

The new .exe will be in `dist/Notepad_Autofill.exe`

---

**Enjoy your portable Notepad with Autofill!** 🎉
