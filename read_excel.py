#!/usr/bin/env python3
import pandas as pd
import json

# Read Excel file
file_path = "Cloudjourney Web counter (1).xlsx"
df = pd.read_excel(file_path)

# Print column names to understand structure
print("Columns in Excel file:")
print(df.columns.tolist())
print("\nFirst few rows:")
print(df.head())

# Extract data and save as JSON for further processing
data = []
for index, row in df.iterrows():
    # Try to find URL and title columns
    row_data = {}
    for col in df.columns:
        if pd.notna(row[col]):
            row_data[col] = str(row[col])
    if row_data:  # Only add non-empty rows
        data.append(row_data)

# Save to JSON file
with open('workshop_data.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"\nExtracted {len(data)} rows of data")
print("Data saved to workshop_data.json")
