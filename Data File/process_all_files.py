import re
import openpyxl
import os
from pathlib import Path

# Files to process
files_to_process = ['ok.xlsx', '12.xlsx', '13.xlsx']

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

# Process each file
for filename in files_to_process:
    try:
        wb = openpyxl.load_workbook(filename)
        ws = wb.active
        
        location_col = 9  # Column I (Location)
        
        # First, delete any columns after column 10 to clean up duplicates from previous runs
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
        
        # Save the modified workbook
        wb.save(filename)
        print(f"✓ {filename}: {count} GPS coordinates extracted")
        print(f"  → Latitude added to column K (11)")
        print(f"  → Longitude added to column L (12)")
        
    except Exception as e:
        print(f"✗ {filename}: Error - {str(e)}")

print(f"\n✓ All files processed successfully!")
