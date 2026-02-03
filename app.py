from flask import Flask, render_template, request, send_file, jsonify
import os
import re
import openpyxl
from io import BytesIO
import traceback

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max file size

# ===== CONFIGURE YOUR FOLDERS HERE =====
# Change these paths to where you want to store your data
DATA_INPUT_FOLDER = r'E:\GPS Data\Input'  # Change this to your input folder
DATA_OUTPUT_FOLDER = r'E:\GPS Data\Output'  # Change this to your output folder
# =======================================

# Create folders if they don't exist
os.makedirs(DATA_INPUT_FOLDER, exist_ok=True)
os.makedirs(DATA_OUTPUT_FOLDER, exist_ok=True)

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
    return render_template('index.html', input_folder=DATA_INPUT_FOLDER, output_folder=DATA_OUTPUT_FOLDER)

@app.route('/settings', methods=['GET', 'POST'])
def settings():
    """Settings page for folder configuration"""
    global DATA_INPUT_FOLDER, DATA_OUTPUT_FOLDER
    
    if request.method == 'POST':
        data = request.get_json()
        new_input = data.get('input_folder', '').strip()
        new_output = data.get('output_folder', '').strip()
        
        if not new_input or not new_output:
            return jsonify({'error': 'Both folders must be specified'}), 400
        
        try:
            os.makedirs(new_input, exist_ok=True)
            os.makedirs(new_output, exist_ok=True)
            
            DATA_INPUT_FOLDER = new_input
            DATA_OUTPUT_FOLDER = new_output
            
            return jsonify({
                'success': True,
                'input_folder': DATA_INPUT_FOLDER,
                'output_folder': DATA_OUTPUT_FOLDER
            })
        except Exception as e:
            return jsonify({'error': f'Error creating folders: {str(e)}'}), 500
    
    return jsonify({
        'input_folder': DATA_INPUT_FOLDER,
        'output_folder': DATA_OUTPUT_FOLDER
    })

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
        
        # Save to input folder
        input_path = os.path.join(DATA_INPUT_FOLDER, file.filename)
        file.save(input_path)
        
        # Process the file
        processed_file, count, error = process_excel_file(input_path)
        
        if error:
            # Clean up input file if error
            try:
                os.remove(input_path)
            except:
                pass
            return jsonify({'error': f'Processing error: {error}'}), 500
        
        if count == 0:
            # Clean up input file if no coordinates found
            try:
                os.remove(input_path)
            except:
                pass
            return jsonify({'error': 'No GPS coordinates found in the file. Make sure the Location column (column I) contains GPS data.'}), 400
        
        # Save to output folder
        output_filename = f'processed_{file.filename}'
        output_path = os.path.join(DATA_OUTPUT_FOLDER, output_filename)
        
        with open(output_path, 'wb') as f:
            f.write(processed_file.getvalue())
        
        # Also send to download
        return send_file(
            processed_file,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            as_attachment=True,
            download_name=output_filename
        )
        
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
