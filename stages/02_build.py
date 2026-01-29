import pandas as pd
import gzip
import shutil
import os

input_path = "download/CTD_chem_gene_ixns.csv.gz"
output_path = "brick/ctd_chemical_gene_interactions.parquet"

os.makedirs("brick", exist_ok=True)

print(f"Processing {input_path}...")

columns = []
# Read the file to find the header line
with gzip.open(input_path, 'rt') as f:
    for i, line in enumerate(f):
        if line.startswith('# Fields:'):
            # The next line contains the fields
            # The debug showed the next line starts with # ChemicalName...
            # But wait, looking at the debug output:
            # Line 26: # Fields:
            # # ChemicalName,ChemicalID,...
            # So yes, it is the next line.
            try:
                header_line = next(f)
            except StopIteration:
                break
            
            clean_line = header_line.lstrip('#').strip()
            columns = clean_line.split(',')
            columns = [c.strip() for c in columns]
            break

print(f"Extracted columns: {columns}")

if not columns:
    print("Error: Could not extract columns from metadata.")
    exit(1)

# Read the csv, skipping comments
try:
    df = pd.read_csv(input_path, comment='#', header=None, compression='gzip')
    
    # Check if column count matches
    if len(df.columns) != len(columns):
        print(f"Warning: Data has {len(df.columns)} columns but header has {len(columns)}.")
        # If mismatch, try to adjust?
        # Usually CTD is consistent.
        # If data has more columns, maybe trailing commas?
        # If data has fewer, maybe parsing error.
    
    df.columns = columns
except Exception as e:
    print(f"Error reading csv: {e}")
    exit(1)

# Clean column names (lowercase, snake_case)
df.columns = [c.strip().lower().replace(' ', '_') for c in df.columns]

print("Final columns:", df.columns)

# Save to parquet
print(f"Saving to {output_path}...")
df.to_parquet(output_path)
print("Build complete.")
