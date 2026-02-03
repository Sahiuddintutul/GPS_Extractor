from flask import Flask, render_template, request, send_file, jsonify
import os
import re
import openpyxl
from io import BytesIO
import traceback

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'

# Create uploads folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

def extract_gps_from_hyperlink(cell_value):
    """Extract GPS coordinates from Google Maps hyperlink formula or direct lat,long"""
    if not cell_value or not isinstance(cell_value, str):
        return None, None
    
    cell_str = str(cell_value).strip()
    
    # First check if it's already in lat,long format
    if ',' in cell_str and cell_str.count(',') == 1:
        parts = cell_str.split(',')
        try:
            lat = float(parts[0].strip())
            lon = float(parts[1].strip())
            return str(lat), str(lon)
        except:
            pass
    
    # Otherwise look for the pattern: ?q=latitude,longitude
    match = re.search(r'\?q=([-\d.]+),([-\d.]+)', cell_str)
    if match:
        latitude = match.group(1)
        longitude = match.group(2)
        return latitude, longitude
    return None, None

def process_excel_file(file_path):
    """Process Excel file and extract GPS coordinates"""
    try:
        wb = openpyxl.load_workbook(file_path)
        ws = wb.active
        
        location_col = 9  # Column I (Location)
        
        # First, delete any columns after column 10 to clean up duplicates
        while ws.max_column > 10:
            ws.delete_cols(11)
        
        # Add new columns for Latitude and Longitude
        latitude_col = 11
        longitude_col = 12
        
        # Add headers (row 4)
        ws.cell(row=4, column=latitude_col).value = "Latitude"
        ws.cell(row=4, column=longitude_col).value = "Longitude"
        
        count = 0
        
        # Iterate through all rows starting from row 5 (data rows)
        for row_num in range(5, ws.max_row + 1):
            cell = ws.cell(row=row_num, column=location_col)
            cell_value = cell.value
            
            latitude, longitude = extract_gps_from_hyperlink(cell_value)
            
            if latitude and longitude:
                # Add latitude and longitude to new columns
                ws.cell(row=row_num, column=latitude_col).value = latitude
                ws.cell(row=row_num, column=longitude_col).value = longitude
                count += 1
        
        # Save to BytesIO object for download
        output = BytesIO()
        wb.save(output)
        output.seek(0)
        
        return output, count, None
        
    except Exception as e:
        return None, 0, str(e)

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload and processing"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not file.filename.endswith(('.xlsx', '.xls')):
            return jsonify({'error': 'Only Excel files (.xlsx, .xls) are supported'}), 400
        
        # Save uploaded file temporarily
        temp_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(temp_path)
        
        # Process the file
        processed_file, count, error = process_excel_file(temp_path)
        
        # Delete temporary file
        os.remove(temp_path)
        
        if error:
            return jsonify({'error': f'Processing error: {error}'}), 500
        
        if count == 0:
            return jsonify({'error': 'No GPS coordinates found in the file. Make sure the Location column (column I) contains GPS data.'}), 400
        
        # Return the processed file
        return send_file(
            processed_file,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            as_attachment=True,
            download_name=f'processed_{file.filename}'
        )
        
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
