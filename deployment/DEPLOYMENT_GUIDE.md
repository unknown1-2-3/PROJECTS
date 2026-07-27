# Deployment Guide

This folder contains files and instructions for distributing the Notepad App.

## Quick Deployment

### Option 1: Direct Distribution

1. Copy `dist/Notepad_Autofill.exe` to your distribution method
2. Users double-click to run
3. No installation needed!

### Option 2: With Configuration

To distribute with pre-configured phrases:

1. Run `Notepad_Autofill.exe`
2. Set up your phrases in "Autofill → Manage Phrases"
3. Close the app
4. Your `autofill_config.json` is updated
5. Distribute both files together:
   - `dist/Notepad_Autofill.exe`
   - `autofill_config.json`

Users extract them to the same folder and run the exe.

### Option 3: Create Installer

For a more professional distribution, use NSIS or InnoSetup:

1. Install NSIS or InnoSetup (free)
2. Create installer script pointing to `dist/Notepad_Autofill.exe`
3. Generate installer .exe for users

## Distribution Methods

### USB Drive Distribution
- Copy `Notepad_Autofill.exe` to USB
- Users run directly from USB (portable!)

### Email Distribution
- Zip `Notepad_Autofill.exe`
- Send via email (file is ~50-80MB)
- Users extract and run

### Web/Cloud Distribution
- Upload to GitHub Releases
- Upload to your website
- Users download and run

### Network Share
- Place on network drive
- Users run from network share
- Config files save locally by default

## File Distribution Checklist

- [ ] `dist/Notepad_Autofill.exe` - Main executable
- [ ] `autofill_config.json` (optional) - Pre-configured phrases
- [ ] `README.md` - User guide
- [ ] `EXAMPLE.txt` - Usage examples

## Version Management

Each time you build a new version:

1. Keep old executable as backup: `Notepad_Autofill_v1.0.exe`
2. Build new version: `Notepad_Autofill.exe`
3. Users can run without uninstalling previous version
4. Each stores its own config file

## Configuration Distribution

### Pre-configured Setup

Create `autofill_config.json` with your company's standard phrases:

```json
{
    "autofill_symbol_open": "[AUTO:",
    "autofill_symbol_close": "]",
    "phrases": {
        "company": "Your Company Name",
        "email": "contact@yourcompany.com",
        "address": "123 Business St, City",
        "phone": "+1-555-0000-0000",
        "website": "www.yourcompany.com"
    }
}
```

Then distribute both:
- `Notepad_Autofill.exe`
- `autofill_config.json`

Users extract to same folder and get your pre-configured phrases!

## Troubleshooting Common Issues

### Users See "Windows Protected Your PC"

This is normal for unsigned executables. Instruct users:
1. Click "More info"
2. Click "Run anyway"
3. Safe - it's just Windows security

### Config File Not Persisting

Ensure users have write permissions in the folder where exe is located.

### App Won't Start

- Check antivirus settings (may quarantine executable)
- Try Run as Administrator
- Check Windows Event Viewer for errors

## File Sizes

- Executable: ~50-80 MB
- Config file: < 1 KB
- Total: ~50-80 MB

(Size includes Python runtime - no separate Python installation needed)

## Supported Systems

- Windows 7 SP1 and later
- Windows 8, 8.1, 10, 11
- 32-bit and 64-bit systems

## Next Steps

1. Place `dist/Notepad_Autofill.exe` in your distribution location
2. Test on target systems
3. Create user documentation
4. Distribute to users

Need help? See `../README.md` and `../EXE_README.md`
