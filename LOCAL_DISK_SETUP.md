# 🎯 Setup Guide - Local Disk Folders

## **Your Configuration**

### **For Windows (Example):**

```
E:\GPS Data\
├── Input\       ← Upload files here
└── Output\      ← Download results here
```

---

## **How to Configure**

### **Step 1: Create Folders**

Create two folders on your local disk:

**Windows:**
```
E:\GPS Data\Input
E:\GPS Data\Output
```

**Or anywhere you prefer:**
- `C:\Users\YourName\Desktop\GPS`
- `D:\Projects\GPS Extractor`
- Your OneDrive folder

---

### **Step 2: Edit app.py**

Open `app.py` in VS Code and find lines 11-12:

```python
DATA_INPUT_FOLDER = r'E:\GPS Data\Input'      # ← Change this
DATA_OUTPUT_FOLDER = r'E:\GPS Data\Output'    # ← And this
```

**Replace with YOUR paths** (use `r'` prefix on Windows):

```python
# Example for Windows
DATA_INPUT_FOLDER = r'C:\Users\YourName\Desktop\GPS\Input'
DATA_OUTPUT_FOLDER = r'C:\Users\YourName\Desktop\GPS\Output'

# Example for Mac
DATA_INPUT_FOLDER = '/Users/YourName/Desktop/GPS/Input'
DATA_OUTPUT_FOLDER = '/Users/YourName/Desktop/GPS/Output'
```

**Save** (Ctrl + S)

---

### **Step 3: Run the App**

```bash
python app.py
```

Open: `http://localhost:5000`

---

## **How It Works**

```
1. You upload file via web interface
   ↓
2. File saved to: INPUT_FOLDER
   ↓
3. App processes GPS coordinates
   ↓
4. Result saved to: OUTPUT_FOLDER
   ↓
5. You get download + file in OUTPUT folder
```

---

## **📂 Your Folder Structure After Use**

```
E:\GPS Data\
├── Input\
│   ├── customers.xlsx         (your uploaded file)
│   ├── locations.xlsx
│   └── survey_data.xlsx
│
└── Output\
    ├── processed_customers.xlsx    (with Latitude & Longitude)
    ├── processed_locations.xlsx
    └── processed_survey_data.xlsx
```

---

## **✅ Complete Windows Setup Example**

**Step 1: Create folders**
```
E:\GPS Data\Input
E:\GPS Data\Output
```

**Step 2: Edit app.py line 11-12**
```python
DATA_INPUT_FOLDER = r'E:\GPS Data\Input'
DATA_OUTPUT_FOLDER = r'E:\GPS Data\Output'
```

**Step 3: Save and run**
```bash
cd "E:\GPS Extractor\GPS Extractor"
python app.py
```

**Step 4: Open browser**
```
http://localhost:5000
```

**Step 5: Upload & Process**
- Upload your Excel file
- Click "Process File"
- Find results in `E:\GPS Data\Output`

---

## **🎯 Benefits**

✅ **All files organized** in one place
✅ **Easy to access** input and output
✅ **Easy backups** - just copy the folders
✅ **Sync to cloud** - put folders on OneDrive/Google Drive
✅ **Share with team** - share the folder

---

## **Customization Examples**

### **OneDrive/Cloud Sync:**
```python
# OneDrive
DATA_INPUT_FOLDER = r'C:\Users\YourName\OneDrive\GPS\Input'
DATA_OUTPUT_FOLDER = r'C:\Users\YourName\OneDrive\GPS\Output'

# Google Drive (if synced)
DATA_INPUT_FOLDER = r'C:\Users\YourName\Google Drive\GPS\Input'
DATA_OUTPUT_FOLDER = r'C:\Users\YourName\Google Drive\GPS\Output'
```

### **Network Folder:**
```python
# Network drive
DATA_INPUT_FOLDER = r'\\server\shared\GPS\Input'
DATA_OUTPUT_FOLDER = r'\\server\shared\GPS\Output'
```

---

## **Troubleshooting**

### **Error: "Path not found"**
- Make sure folders exist
- Check spelling of path
- Use full path (not relative)

### **Error: "Access denied"**
- Make sure you have write permissions
- Run VS Code as Administrator

### **Files not appearing**
- Refresh your file explorer
- Check if path is correct in app.py
- Make sure folders are created

---

**Ready to go!** Edit app.py, set your paths, and run! 🚀
