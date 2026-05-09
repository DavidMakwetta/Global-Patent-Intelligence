import pandas as pd
import os

def clean_patent_data():
    print("Starting the final cleaning process...")
    data_path = 'data/'
    
    # 1. CLEAN PATENTS [cite: 48-53]
    print("Cleaning Patents...")
    patents = pd.read_csv(os.path.join(data_path, 'g_patent.tsv'), sep='\t', nrows=10000, low_memory=False)
    
    patents['abstract'] = "No abstract available"  
    clean_pats = patents[['patent_id', 'patent_title', 'abstract', 'patent_date']].copy()
    clean_pats.columns = ['patent_id', 'title', 'abstract', 'date']
    clean_pats['year'] = pd.to_datetime(clean_pats['date'], errors='coerce').dt.year
    clean_pats.to_csv('clean_patents.csv', index=False)
    print("-> clean_patents.csv created.")

    # 2. CLEAN INVENTORS [cite: 54-57]
    print("Cleaning Inventors...")
    inventors = pd.read_csv(os.path.join(data_path, 'g_inventor_disambiguated.tsv'), sep='\t', nrows=10000, low_memory=False)
    inventors['name'] = inventors['disambig_inventor_name_first'].fillna('') + " " + inventors['disambig_inventor_name_last'].fillna('')
    inventors['country'] = 'Unknown' 
    
    clean_inv = inventors[['inventor_id', 'patent_id', 'name', 'country']]
    clean_inv.to_csv('clean_inventors.csv', index=False)
    print("-> clean_inventors.csv created.")

    # 3. CLEAN COMPANIES [cite: 58-60]
    print("Cleaning Companies...")
    companies = pd.read_csv(os.path.join(data_path, 'g_assignee_disambiguated.tsv'), sep='\t', nrows=10000, low_memory=False)
    clean_comp = companies[['assignee_id', 'patent_id', 'disambig_assignee_organization']].copy()
    clean_comp.columns = ['company_id', 'patent_id', 'company_name']
    clean_comp.to_csv('clean_companies.csv', index=False)
    print("-> clean_companies.csv created.")

if __name__ == "__main__":
    clean_patent_data()