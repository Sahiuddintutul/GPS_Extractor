# 🚀 GPS Extractor Web App - Quick Start

## **Run on Your Computer**

### **Windows Users:**

**Step 1: Install Flask**
```bash
pip install flask
```

**Step 2: Navigate to folder**
```bash
cd "E:\GPS Extractor\GPS Extractor"
```

**Step 3: Start the web app**
```bash
python app.py
```

**Step 4: Open in browser**
```
http://localhost:5000
```

---

### **Mac/Linux Users:**

**Step 1: Install Flask**
```bash
pip3 install flask
```

**Step 2: Navigate to folder**
```bash
cd "/Users/md.sahiuddin/Library/CloudStorage/OneDrive-Personal(2)/OFFICE SOKRIO/My Apps/GPS Extractor"
```

**Step 3: Start the web app**
```bash
python3 app.py
```

**Step 4: Open in browser**
```
http://localhost:5000
```

---

## **Using the Web App**

1. **See the interface** - Beautiful upload box
2. **Upload file** - Drag & drop or click to upload Excel file
3. **Process** - Click "Process File" button
4. **Download** - Get your processed file instantly!

---

## **What You Get**

✅ **Latitude column** - Extracted GPS latitude
✅ **Longitude column** - Extracted GPS longitude  
✅ **All data preserved** - Nothing lost, nothing changed
✅ **Ready to use** - Download immediately

---

## **File Requirements**

- Format: `.xlsx` or `.xls`
- Location column: **Column I** (with GPS data)
- Max size: **50MB**

---

## **Features**

🎨 **Beautiful UI** - Modern, responsive design
📤 **Drag & Drop** - Easy file upload
⚡ **Fast** - Instant processing
💾 **Auto Download** - No manual steps
🔒 **Safe** - Local processing only

---

## **Troubleshooting**

### **Flask not found?**
```bash
pip install flask
```

### **Port 5000 already in use?**
Edit `app.py` line at bottom, change `port=5000` to `port=5001`

### **File not processing?**
- Make sure Location is in column I
- File must be .xlsx format
- Check file size (max 50MB)

---

## **Stop the App**

Press **Ctrl + C** in terminal

---

**Ready to go!** 🎉

Visit: `http://localhost:5000`
