import re
import openpyxl

# Load the Excel workbook
wb = openpyxl.load_workbook('ok.xlsx')
ws = wb.active

# Get the Location column index (column I, which is column 9)
location_col = 9

# Extract GPS coordinates from hyperlinks
def extract_gps_from_hyperlink(cell_value):
    """Extract GPS coordinates from Google Maps hyperlink formula"""
    if not cell_value or not isinstance(cell_value, str):
        return None
    
    # Look for the pattern: ?q=latitude,longitude
    match = re.search(r'\?q=([-\d.]+),([-\d.]+)', str(cell_value))
    if match:
        latitude = match.group(1)
        longitude = match.group(2)
        return f"{latitude},{longitude}"
    return None

# Iterate through rows starting from row 5 (data rows)
count = 0
for row_num in range(5, ws.max_row + 1):
    cell = ws.cell(row=row_num, column=location_col)
    cell_value = cell.value
    
    gps_coords = extract_gps_from_hyperlink(cell_value)
    
    if gps_coords:
        print(f"Row {row_num}: Extracted GPS = {gps_coords}")
        # Replace the hyperlink with just the GPS coordinates
        cell.value = gps_coords
        # Remove the hyperlink
        if cell.hyperlink:
            cell.hyperlink = None
        count += 1

# Save the modified workbook
wb.save('ok.xlsx')
print(f"\n✓ GPS coordinates extracted successfully!")
print(f"✓ Total rows processed: {count}")
print(f"✓ File saved: ok.xlsx")
