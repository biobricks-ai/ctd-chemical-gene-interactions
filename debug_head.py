import gzip

input_path = "download/CTD_chem_gene_ixns.csv.gz"
found = False
with gzip.open(input_path, 'rt') as f:
    for i, line in enumerate(f):
        if line.startswith('# Fields:'):
            print(f"Line {i}: {line.strip()}")
            found = True
            # print next 3 lines
            for _ in range(3):
                print(f.readline().strip())
            break
if not found:
    print("Fields line not found in first pass.")
