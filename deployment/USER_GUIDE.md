# Notepad with Autofill - User Installation Guide

## 🚀 Getting Started

### Option 1: Just Run It (Easiest)

1. **Download** `Notepad_Autofill.exe`
2. **Double-click** to run
3. **Done!** No installation needed

### Option 2: Create Desktop Shortcut

1. **Right-click** `Notepad_Autofill.exe`
2. Select **"Send to" → "Desktop (create shortcut)"**
3. Now you have a desktop icon to launch the app

## ⚙️ First Run Setup

When you first run the app:

1. The app will create `autofill_config.json` automatically
2. Default phrases are already included:
   - `[AUTO:email]`
   - `[AUTO:phone]`
   - `[AUTO:date]`
   - `[AUTO:name]`
   - `[AUTO:address]`

## 📝 Quick Tutorial

### Basic Usage

1. **Type your text:**
   ```
   Hello [AUTO:name], your email is [AUTO:email]
   ```

2. **Press Ctrl+E** (or go to Autofill → Process Autofill)

3. **See the magic:**
   ```
   Hello Your Name, your email is your.email@example.com
   ```

### Add Your Own Phrases

1. Click **Autofill → Manage Phrases**
2. Enter:
   - **Key:** `company`
   - **Value:** `Your Company Name`
3. Click **Add/Update**
4. Now use `[AUTO:company]` in your text!

### Change the Symbol Format

Default: `[AUTO:key]`

To change:

1. Click **Autofill → Settings**
2. Change opening symbol: `/* AUTO:` (example)
3. Change closing symbol: `*/`
4. Now use patterns like: `/* AUTO: email */`
5. Click **Save**

## ⌨️ Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| Ctrl+N   | New file |
| Ctrl+O   | Open file |
| Ctrl+S   | Save file |
| Ctrl+E   | Process autofill |
| Ctrl+Z   | Undo |
| Ctrl+C   | Copy |
| Ctrl+V   | Paste |

## 📂 File Management

### Save Files

1. Click **File → Save** (or Ctrl+S)
2. Choose a location
3. Name your file (e.g., `letter.txt`)
4. Click **Save**

### Open Existing Files

1. Click **File → Open** (or Ctrl+O)
2. Browse to your file
3. Click **Open**

### Create Templates

1. Write your template with autofill patterns
2. Save it: **File → Save**
3. Later: **File → Open** the template
4. Edit and press Ctrl+E to autofill!

## 🔧 Advanced: Pre-configured Setup

If you received the app with `autofill_config.json`:

1. Make sure both files are in the same folder:
   - `Notepad_Autofill.exe`
   - `autofill_config.json`
2. Run the exe - your phrases are already loaded!

## ⚠️ Important Notes

### Windows Security Warning

If you see "Windows protected your PC":
1. Click **More info**
2. Click **Run anyway**
3. This is safe - just Windows being cautious

### File Permissions

Make sure you can write to the folder where the exe is located.

If you can't:
- Move the exe to a different folder (like Documents)
- Or run as Administrator (right-click → Run as administrator)

### Portable Usage

This app is fully portable:
- ✅ Works on USB drive
- ✅ Works on network share
- ✅ Works anywhere - no installation needed!

## 📚 Examples

### Example 1: Business Letter Template

```
[AUTO:date]

Dear [AUTO:name],

Thank you for your inquiry. You can reach us at [AUTO:phone] or [AUTO:email].

Our office is located at:
[AUTO:address]

Best regards,
[AUTO:company]
```

After pressing Ctrl+E:
```
2026-07-27

Dear Your Name,

Thank you for your inquiry. You can reach us at +1-555-0123 or your.email@example.com.

Our office is located at:
123 Main Street, City, State 12345

Best regards,
Your Company Name
```

### Example 2: Custom Phrases

Add phrases for:
- Your job title: `[AUTO:title]`
- Your website: `[AUTO:website]`
- Your fax: `[AUTO:fax]`
- Anything else!

## 🆘 Troubleshooting

### App won't start

**Solution:** Right-click → Run as Administrator

### Autofill not working

**Solution:** Check your pattern format matches the symbols
- Default: `[AUTO:key]`
- Check phrase exists in Manage Phrases

### Can't save files

**Solution:** Try saving to Documents folder instead

### Phrases disappear after restart

**Solution:** Make sure `autofill_config.json` is in the same folder as the exe

## 💡 Tips & Tricks

1. **Create letter templates** with autofill patterns
2. **Reuse configurations** by copying the config file
3. **Backup your phrases** by copying `autofill_config.json`
4. **Share templates** with colleagues (just send the .txt file)

## 📞 Need Help?

- See the examples in the app: **Help → How to Use Autofill**
- Check **Help → About** for version info

---

**Happy writing!** ✨
