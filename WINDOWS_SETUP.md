# 🪟 GPS Extractor - Windows Installation Guide

## For Users WITHOUT VS Code or Programming Experience

### ✅ Step 1: Install Python (if not already installed)

1. Go to: https://www.python.org/downloads/
2. Click **"Download Python 3.10"** (or latest version)
3. **⚠️ IMPORTANT**: Check the box **"Add Python to PATH"**
4. Click **"Install Now"**
5. Wait for installation to complete

**Verify Python is installed:**
- Press `Windows Key + R`
- Type: `cmd` and press Enter
- Type: `python --version`
- You should see: `Python 3.X.X`

---

### ✅ Step 2: Install Required Libraries

1. Open Command Prompt:
   - Press `Windows Key + R`
   - Type: `cmd`
   - Press Enter

2. Copy and paste this command:
   ```
   pip install pandas openpyxl
   ```

3. Press Enter and wait for installation to complete

---

### ✅ Step 3: Add Your Excel Files

1. Open the folder: **GPS Extractor**
2. Go to: **Data File** folder
3. Place your `.xlsx` files here (the ones with location data)

---

### ✅ Step 4: Run the Extraction

**Option A - EASIEST (Just double-click):**
1. Go to the **GPS Extractor** folder
2. Double-click: **`run_extraction.bat`**
3. A command window will open and process your files
4. When done, press any key to close

**Option B - Using Command Prompt:**
1. Press `Windows Key + R`
2. Type: `cmd`
3. Navigate to your GPS Extractor folder, then paste:
   ```
   cd "Your\Full\Path\To\GPS Extractor\Data File"
   python process_all_files.py
   copy *.xlsx "..\Output\"
   echo Complete! Check Output folder
   ```

---

### ✅ Step 5: Get Your Results

1. Go to: **GPS Extractor → Output** folder
2. Your processed files are ready to use!

---

## 📊 What Each File Does

| File | Purpose |
|------|---------|
| `run_extraction.bat` | **CLICK THIS** - Automatically processes all files |
| `process_all_files.py` | Does the GPS extraction (runs automatically) |
| `requirements.txt` | List of Python packages needed |
| `Data File/` | Where you ADD your Excel files |
| `Output/` | Where your RESULTS go |

---

## ❓ Troubleshooting

### Problem: "Python not found"
**Solution:**
1. Uninstall Python
2. Reinstall from https://www.python.org
3. **Make sure you check "Add Python to PATH"** during installation

### Problem: "ModuleNotFoundError: No module named 'pandas'"
**Solution:**
1. Open Command Prompt
2. Run: `pip install pandas openpyxl`
3. Try again

### Problem: File is not processing
**Solution:**
1. Make sure your Excel file has a "Location" column (9th column)
2. Location cells must contain hyperlinks with coordinates like: `?q=22.42,92.00`

---

## 📝 Quick Reference

**For Windows Users - Do This:**

1. ✓ Install Python from python.org (check "Add to PATH")
2. ✓ Run Command Prompt: `pip install pandas openpyxl`
3. ✓ Put Excel files in `Data File` folder
4. ✓ Double-click `run_extraction.bat`
5. ✓ Get results from `Output` folder

**That's it!** No VS Code needed! 🎉
