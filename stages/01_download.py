import requests
import os

url = "http://ctdbase.org/reports/CTD_chem_gene_ixns.csv.gz"
output_path = "download/CTD_chem_gene_ixns.csv.gz"

os.makedirs("download", exist_ok=True)

print(f"Downloading {url} to {output_path}...")
response = requests.get(url, stream=True)
response.raise_for_status()

with open(output_path, "wb") as f:
    for chunk in response.iter_content(chunk_size=8192):
        f.write(chunk)

print("Download complete.")
