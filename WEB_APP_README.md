# 🌐 GPS Extractor Web App

A modern web application to upload Excel files and automatically extract GPS coordinates into separate Latitude and Longitude columns.

## ✨ Features

- 📤 **Easy Upload** - Drag & drop or click to upload
- ⚡ **Fast Processing** - Processes files instantly
- 📊 **Automatic Extraction** - Extracts GPS from hyperlinks or direct coordinates
- 💾 **Instant Download** - Download processed file immediately
- 🎨 **Beautiful UI** - Modern, responsive interface
- 🔒 **Safe** - Files processed locally, nothing stored

## 🚀 Quick Start

### **Windows**

1. **Install Flask:**
```bash
pip install flask
```

2. **Run the app:**
```bash
cd "E:\GPS Extractor\GPS Extractor"
python app.py
```

3. **Open in browser:**
```
http://localhost:5000
```

### **Mac/Linux**

1. **Install Flask:**
```bash
pip3 install flask
```

2. **Run the app:**
```bash
cd "/Users/md.sahiuddin/Library/CloudStorage/OneDrive-Personal(2)/OFFICE SOKRIO/My Apps/GPS Extractor"
python3 app.py
```

3. **Open in browser:**
```
http://localhost:5000
```

---

## 📝 How to Use

1. **Visit** `http://localhost:5000`
2. **Upload** your Excel file (.xlsx or .xls)
3. **Click** "Process File"
4. **Download** your processed file with GPS coordinates extracted!

---

## 📊 Input Format

Your Excel file should have:
- **Column I (Location):** Contains either:
  - Google Maps hyperlinks: `=HYPERLINK("https://www.google.com/maps?q=22.42,92.00", "...")`
  - Or direct coordinates: `22.42,92.00`

---

## 📤 Output Format

The processed file will have:
- **Column I:** Location (original data preserved)
- **Column K:** Latitude (extracted)
- **Column L:** Longitude (extracted)
- **All other columns:** Unchanged

---

## 🔧 File Structure

```
GPS Extractor/
├── app.py                  ← Main Flask app
├── requirements.txt        ← Python dependencies
├── templates/
│   └── index.html         ← Web interface
└── uploads/               ← Temporary upload folder (auto-created)
```

---

## 🌍 Deploy to Internet

### **Option 1: Use Heroku (Free)**

1. Create account at https://www.heroku.com
2. Install Heroku CLI
3. Add `Procfile`:
```
web: python app.py
```

4. Deploy:
```bash
heroku login
heroku create your-app-name
git push heroku main
```

### **Option 2: Use Pythonanywhere (Easy)**

1. Go to https://www.pythonanywhere.com
2. Upload your files
3. Configure and run

### **Option 3: Use AWS, Google Cloud, Azure**

See deployment guides in their documentation.

---

## 📋 Requirements

- Python 3.7+
- Flask 2.0+
- pandas 2.0+
- openpyxl 3.0+

Install all:
```bash
pip install -r requirements.txt
```

---

## 🐛 Troubleshooting

### **Port already in use:**
```bash
python app.py --port 5001
```

### **Module not found:**
```bash
pip install -r requirements.txt
```

### **File not processing:**
- Make sure Location column is in column I
- File must be .xlsx or .xls format
- File size must be under 50MB

---

## 📞 Support

For issues, check:
1. Is Flask installed? `pip install flask`
2. Is the app running? Should see "Running on http://localhost:5000"
3. Are you using correct Excel format?

---

**Enjoy using GPS Extractor Web App!** 🚀
