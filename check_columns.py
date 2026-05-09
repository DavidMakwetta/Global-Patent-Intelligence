import pandas as pd
import os

def check_headers():
    data_path = 'data/'
    files = [
        'g_patent.tsv', 
        'g_inventor_disambiguated.tsv', 
        'g_assignee_disambiguated.tsv'
    ]
    
    print("--- DATASET COLUMN ---")
    
    for file in files:
        file_path = os.path.join(data_path, file)
        if os.path.exists(file_path):
        
            df = pd.read_csv(file_path, sep='\t', nrows=0)
            print(f"\nFile: {file}")
            print(f"Columns: {df.columns.tolist()}")
        else:
            print(f"\nFile NOT FOUND: {file}")

if __name__ == "__main__":
    check_headers()