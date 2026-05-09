Project Name: Global Patent Intelligence Data Pipeline

1. LINKS:
- Dashboard:   https://global-patent-intelligence-hnxxqdfwga78cxrw5syhjs.streamlit.app/
- GitHub Repo: https://github.com/DavidMakwetta/Global-Patent-Intelligence

2. PROJECT OVERVIEW:
This pipeline processes USPTO patent data using Python and SQLite.
- data_cleaning.py: Loads and cleans raw TSV data.
- database_manager.py: Normalizes data into a SQL database.
- main_report.py: Runs advanced SQL (CTEs, Window Functions) and exports JSON/CSV.
- dashboard.py: Streamlit-based visual interface for trends and rankings.
