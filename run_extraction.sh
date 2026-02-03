#!/bin/bash
cd "/Users/md.sahiuddin/Library/CloudStorage/OneDrive-Personal(2)/OFFICE SOKRIO/My Apps/GPS Extractor/Data File"
python3 process_all_files.py
cp *.xlsx "../Output/"
echo ""
echo "✓ Complete! All files processed and saved to Output folder"
echo "✓ Check Output folder for your results"
