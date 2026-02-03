# GPS EXTRACTOR - QUICK START

## 🪟 WINDOWS USERS (No VS Code needed!)

**1. Install Python once:**
   - Go to https://www.python.org/downloads/
   - Download and install
   - ⚠️ Check "Add Python to PATH"

**2. Install libraries (in Command Prompt):**
   ```
   pip install pandas openpyxl
   ```

**3. Add your Excel files to:** `Data File` folder

**4. Double-click:** `run_extraction.bat`

**5. Check results in:** `Output` folder

---

## 🍎 MAC/LINUX USERS

**1. Install dependencies:**
   ```
   pip3 install -r requirements.txt
   ```

**2. Add your Excel files to:** `Data File` folder

**3. Run:**
   ```
   ./run_extraction.sh
   ```

**4. Check results in:** `Output` folder

---

## 📖 DETAILED GUIDES

- **Windows users:** Read `WINDOWS_SETUP.md`
- **Mac/Linux users:** Read `README.md`

---

## 📁 FOLDER STRUCTURE

```
GPS Extractor/
├── run_extraction.bat     ← WINDOWS: Double-click this
├── run_extraction.sh      ← MAC/LINUX: Run this
├── WINDOWS_SETUP.md       ← Windows instructions
├── README.md              ← General instructions
├── requirements.txt       ← Python packages
│
├── Data File/
│   ├── process_all_files.py
│   └── [Add your .xlsx files here]
│
└── Output/
    └── [Results go here]
```

**Questions?** Read the setup guide for your OS!
