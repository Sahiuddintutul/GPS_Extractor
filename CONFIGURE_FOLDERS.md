# 📁 Configure Local Disk Folders for GPS Extractor

## **Step 1: Create Folders on Your Local Disk**

### **Windows Example:**

Create two folders:
```
E:\GPS Data\
├── Input\      (your data files go here)
└── Output\     (processed files appear here)
```

**Or use any location you prefer:**
```
C:\Users\YourName\Desktop\GPS Data\
C:\GPS Extraction\
D:\Work\GPS Extractor\
```

---

## **Step 2: Update the Flask App**

### **On Windows:**

Open `app.py` in VS Code and find these lines (around line 10-12):

```python
# ===== CONFIGURE YOUR FOLDERS HERE =====
DATA_INPUT_FOLDER = r'E:\GPS Data\Input'
DATA_OUTPUT_FOLDER = r'E:\GPS Data\Output'
# =======================================
```

**Change the paths to your folders:**

```python
# Example 1: Desktop
DATA_INPUT_FOLDER = r'C:\Users\YourName\Desktop\GPS Data\Input'
DATA_OUTPUT_FOLDER = r'C:\Users\YourName\Desktop\GPS Data\Output'

# Example 2: Custom location
DATA_INPUT_FOLDER = r'D:\Work\GPS Files\Input'
DATA_OUTPUT_FOLDER = r'D:\Work\GPS Files\Output'

# Example 3: OneDrive
DATA_INPUT_FOLDER = r'C:\Users\YourName\OneDrive\GPS\Input'
DATA_OUTPUT_FOLDER = r'C:\Users\YourName\OneDrive\GPS\Output'
```

**Save the file** (Ctrl + S)

---

### **On Mac/Linux:**

```python
# ===== CONFIGURE YOUR FOLDERS HERE =====
DATA_INPUT_FOLDER = '/Users/YourName/Desktop/GPS Data/Input'
DATA_OUTPUT_FOLDER = '/Users/YourName/Desktop/GPS Data/Output'
# =======================================
```

Or:
```python
DATA_INPUT_FOLDER = '/Users/md.sahiuddin/Library/CloudStorage/OneDrive-Personal(2)/OFFICE SOKRIO/My Apps/GPS Extractor/Input'
DATA_OUTPUT_FOLDER = '/Users/md.sahiuddin/Library/CloudStorage/OneDrive-Personal(2)/OFFICE SOKRIO/My Apps/GPS Extractor/Output'
```

---

## **Step 3: Run the App**

### **Windows:**
```bash
cd "E:\GPS Extractor\GPS Extractor"
python app.py
```

### **Mac/Linux:**
```bash
python3 app.py
```

---

## **Step 4: How It Works**

### **Workflow:**

```
1. User uploads file from web app
   ↓
2. File saved to: YOUR_INPUT_FOLDER
   ↓
3. App processes it
   ↓
4. File saved to: YOUR_OUTPUT_FOLDER
   ↓
5. User gets download + copy in OUTPUT folder
```

### **Your Folder Structure:**

```
E:\GPS Data\
├── Input\
│   ├── file1.xlsx (uploaded file - kept here)
│   ├── file2.xlsx
│   └── file3.xlsx
│
└── Output\
    ├── processed_file1.xlsx (results here)
    ├── processed_file2.xlsx
    └── processed_file3.xlsx
```

---

## **📋 Complete Example**

### **Windows Setup:**

1. **Create folders:**
   - `E:\GPS Data\Input`
   - `E:\GPS Data\Output`

2. **Edit app.py line 11-12:**
   ```python
   DATA_INPUT_FOLDER = r'E:\GPS Data\Input'
   DATA_OUTPUT_FOLDER = r'E:\GPS Data\Output'
   ```

3. **Save file**

4. **Run:**
   ```bash
   python app.py
   ```

5. **Open:** `http://localhost:5000`

6. **Upload** → Files appear in `E:\GPS Data\Input`
7. **Process** → Results in `E:\GPS Data\Output`

---

## **🎯 Quick Reference**

| Element | What To Do |
|---------|-----------|
| **Input Folder** | Where uploaded files are saved |
| **Output Folder** | Where processed files are saved |
| **Both folders** | Created automatically if they don't exist |
| **Path format** | Use `r'C:\path\to\folder'` on Windows |
| **Path format** | Use `'/path/to/folder'` on Mac/Linux |

---

## **✅ Verification**

After running the app and uploading:

**Check folders:**
- ✓ Input folder has your original file
- ✓ Output folder has `processed_filename.xlsx`
- ✓ Browser downloads the file too

---

**Done!** Your app now uses your local disk folders! 🎉
