import sqlite3
import pandas as pd
import json

def generate_report():
    conn = sqlite3.connect('patent_system.db')
    print("\n" + "="*20 + " GLOBAL PATENT INTELLIGENCE REPORT " + "="*20)

    # Top Inventors with Ranking
    ranking_query = """
    SELECT name, COUNT(patent_id) as count,
           RANK() OVER (ORDER BY COUNT(patent_id) DESC) as rank
    FROM inventors GROUP BY name LIMIT 5
    """
    top_inv = pd.read_sql_query(ranking_query, conn)
    print("\nTOP RANKED INVENTORS:")
    print(top_inv.to_string(index=False))

    # Top Companies
    top_comp = pd.read_sql_query("SELECT company_name, COUNT(patent_id) as count FROM companies GROUP BY company_name ORDER BY count DESC LIMIT 5", conn)
    print("\n TOP COMPANIES:")
    print(top_comp.to_string(index=False))

    # Countries
    countries = pd.read_sql_query("SELECT country, COUNT(patent_id) as count FROM inventors GROUP BY country ORDER BY count DESC", conn)
    print("\n PATENTS BY COUNTRY:")
    print(countries.to_string(index=False))

    # Trends
    trends = pd.read_sql_query("SELECT year, COUNT(patent_id) as count FROM patents GROUP BY year ORDER BY year ASC", conn)
    print("\n YEARLY TRENDS (First 5 Years):")
    print(trends.head().to_string(index=False))

    
    join_data = pd.read_sql_query("""
        SELECT p.patent_id, p.title, i.name as inventor 
        FROM patents p 
        JOIN inventors i ON p.patent_id = i.patent_id 
        LIMIT 3""", conn)
    print("\n  JOIN QUERY SAMPLE (Patent + Inventor):")
    print(join_data.to_string(index=False))

    # EXPORTS
    print("\n" + "-"*60)
    
    
    top_inv.to_csv('top_inventors.csv', index=False)
    top_comp.to_csv('top_companies.csv', index=False)
    
    report_dict = {
        "top_inventors": top_inv.to_dict(orient='records'),
        "top_companies": top_comp.to_dict(orient='records'),
        "trends": trends.to_dict(orient='records')
    }
    with open('report.json', 'w') as f:
        json.dump(report_dict, f, indent=4)

    conn.close()

if __name__ == "__main__":
    generate_report()