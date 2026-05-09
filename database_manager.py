import sqlite3
import pandas as pd

def setup_database():
    print("Connecting to SQLite database...")
    # create 'patent_system.db'
    conn = sqlite3.connect('patent_system.db')
    cursor = conn.cursor()

    # 1. Create Tables [cite: 46-64]
    print("Creating tables...")
    cursor.executescript('''
        DROP TABLE IF EXISTS patents;
        DROP TABLE IF EXISTS inventors;
        DROP TABLE IF EXISTS companies;

        CREATE TABLE patents (
            patent_id TEXT PRIMARY KEY,
            title TEXT,
            abstract TEXT,
            date TEXT,
            year INTEGER
        );

        CREATE TABLE inventors (
            inventor_id TEXT,
            patent_id TEXT,
            name TEXT,
            country TEXT,
            FOREIGN KEY (patent_id) REFERENCES patents (patent_id)
        );

        CREATE TABLE companies (
            company_id TEXT,
            patent_id TEXT,
            company_name TEXT,
            FOREIGN KEY (patent_id) REFERENCES patents (patent_id)
        );
    ''')

    # 2. Load Clean CSVs into SQL [cite: 25, 40]
    print("Loading data from CSVs into SQL tables...")
    
    patents_df = pd.read_csv('clean_patents.csv')
    patents_df.to_sql('patents', conn, if_exists='append', index=False)

    inventors_df = pd.read_csv('clean_inventors.csv')
    inventors_df.to_sql('inventors', conn, if_exists='append', index=False)

    companies_df = pd.read_csv('clean_companies.csv')
    companies_df.to_sql('companies', conn, if_exists='append', index=False)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    setup_database()