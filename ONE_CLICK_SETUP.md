# 🚀 GPS EXTRACTOR - ONE CLICK SETUP

## Windows Users: Just Follow These 3 Simple Steps!

---

## **Step 1️⃣ - INSTALL (One Time Only)**

### Double-click: `INSTALL.bat`

This will automatically:
- ✓ Check if Python is installed
- ✓ Install Python libraries (pandas, openpyxl)
- ✓ Show you when complete

**When done:** Close the window and go to Step 2

---

## **Step 2️⃣ - ADD YOUR FILES**

1. Open folder: `GPS Extractor`
2. Go to: `Data File` folder
3. Copy your Excel files here (.xlsx files)

---

## **Step 3️⃣ - RUN & GET RESULTS**

### Double-click: `run_extraction.bat`

- Automatically processes all files in Data File folder
- Results appear in `Output` folder automatically
- That's it! ✓

---

## 📁 File Structure

```
GPS Extractor/
│
├── 🔧 INSTALL.bat          ← RUN THIS FIRST (one time)
├── ▶️  run_extraction.bat   ← RUN THIS to process files
├── 📖 WINDOWS_SETUP.md     ← Read if you have issues
├── 📖 START_HERE.md        ← Quick reference
│
├── 📂 Data File/           ← ADD YOUR FILES HERE
│   ├── process_all_files.py
│   └── [your .xlsx files go here]
│
└── 📂 Output/              ← YOUR RESULTS GO HERE
    └── [processed files appear here]
```

---

## ⚙️ System Requirements

- Windows 10 or higher
- Internet connection (for initial install)
- ~500 MB free space

---

## 🎯 The Workflow

```
1. Download GPS Extractor folder
   ↓
2. Double-click INSTALL.bat (one time)
   ↓
3. Add Excel files to Data File folder
   ↓
4. Double-click run_extraction.bat
   ↓
5. Open Output folder → Done! ✓
```

---

## ❓ Common Issues & Solutions

### Issue: "Python not found"
**→** Python isn't installed. Visit https://www.python.org and install it first, then run INSTALL.bat

### Issue: Files not processing
**→** Make sure your Excel files:
   - Are .xlsx format
   - Have a Location column (9th column)
   - Location cells contain hyperlinks with GPS coordinates

### Issue: INSTALL.bat won't run
**→** Right-click → Run as Administrator

---

## ✅ You're Ready!

Just use these two buttons:

| Button | When | What It Does |
|--------|------|-------------|
| **INSTALL.bat** | First time only | Installs everything |
| **run_extraction.bat** | Every time | Processes your files |

**That's literally all you need to know!** 🎉
