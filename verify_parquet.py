import pandas as pd
try:
    df = pd.read_parquet("brick/ctd_chemical_gene_interactions.parquet")
    print(f"Successfully read parquet. Shape: {df.shape}")
except Exception as e:
    print(f"Failed to read parquet: {e}")
