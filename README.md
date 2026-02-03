# GPS Extractor Tool

Extract GPS coordinates from Excel files with location hyperlinks.

## 📋 Setup Instructions (for new user)

### 1. Install Python Dependencies
Run this command once:
```bash
pip3 install -r requirements.txt
```

### 2. Add Your Excel Files
Place your Excel files in the `Data File/` folder.

### 3. Run the Extraction
**On Mac/Linux:**
```bash
./run_extraction.sh
```

**Or use this command:**
```bash
cd "Data File" && python3 process_all_files.py && cp *.xlsx "../Output/"
```

### 4. Get Results
Find your processed files in the `Output/` folder.

## 📊 What It Does
- ✓ Extracts GPS coordinates from Location column hyperlinks
- ✓ Converts format: `=HYPERLINK("https://www.google.com/maps?q=LAT,LON", ...)` → `LAT,LON`
- ✓ Keeps all other data unchanged
- ✓ Processes all Excel files at once

## 📁 Folder Structure
```
GPS Extractor/
├── run_extraction.sh          (main script to run)
├── requirements.txt           (Python packages needed)
├── README.md                  (this file)
├── Data File/
│   ├── process_all_files.py   (processing script)
│   └── (add your .xlsx files here)
├── Output/                    (results go here)
└── .venv/                     (optional: virtual environment)
```

## ❓ Troubleshooting
If you get "command not found" errors:
1. Make sure you have Python 3 installed: `python3 --version`
2. Install requirements: `pip3 install -r requirements.txt`
3. Make the script executable: `chmod +x run_extraction.sh`
