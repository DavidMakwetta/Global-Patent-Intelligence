import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

# 1. Page Configuration
st.set_page_config(
    page_title="Patent Intelligence", 
    layout="wide", 
    initial_sidebar_state="expanded" 
)

# 2. CSS for Sidebar and Banner Styling
st.markdown("""
    <style>
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: #1c2b46;
        color: white;
    }
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3, [data-testid="stSidebar"] p {
        color: white !important;
    }
    /* Metric Boxes in Sidebar */
    [data-testid="stMetricValue"] {
        color: #4da3ff !important;
        font-size: 24px;
    }
    /* Main background */
    .stApp {
        background-color: #fcfcfc;
    }
    /* Chart and Table Headers */
    h3 {
        font-weight: 700;
        color: #1c2b46;
        margin-top: 2px;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. Database Utility
def get_data(query):
    conn = sqlite3.connect('patent_system.db')
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

# 4. FIXED SIDEBAR CONTENT
with st.sidebar:
    st.title("Dashbaord")
    st.markdown("---")
    
    st.subheader("Key Performance Indicators")
    
    try:
        total_pats = get_data("SELECT COUNT(*) as count FROM patents").iloc[0,0]
        total_inv = get_data("SELECT COUNT(DISTINCT inventor_id) as count FROM inventors").iloc[0,0]
        total_comp = get_data("SELECT COUNT(DISTINCT company_name) as count FROM companies").iloc[0,0]
    except:
        total_pats, total_inv, total_comp = 0, 0, 0

    st.metric("Total Documents", f"{total_pats:,}")
    st.metric("Global Inventors", f"{total_inv:,}")
    st.metric("Registered Companies", f"{total_comp:,}")
    
    st.markdown("---")
    st.subheader("Data Export Status")
    st.success("Database: Connected")
    st.caption("Last updated: May 2026")

# 5. MAIN INTERFACE BANNER (White Title on Navy Background)
st.markdown("""
    <div style="background-color:#1c2b46; padding:15px; border-radius:15px; margin-bottom:2px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
        <h1 style="color:white; text-align:center; margin:0; font-family: 'Segoe UI', sans-serif;">Global Patent Intelligence Dashboard</h1>
        <p style="color:#4da3ff; text-align:center; margin:3px 0 0 0; font-size:1.1em;">Strategic oversight of intellectual property and technological trends</p>
    </div>
    """, unsafe_allow_html=True)

# 6. Analytics Section
col1, col2 = st.columns(2)

with col1:
    st.subheader("Top Inventor Rankings")
    inv_df = get_data("SELECT name, COUNT(patent_id) as count FROM inventors GROUP BY name ORDER BY count DESC LIMIT 10")
    fig1 = px.bar(
        inv_df, x='count', y='name', 
        orientation='h', 
        template="plotly_white",
        color_discrete_sequence=['#1c2b46']
    )
    fig1.update_layout(yaxis={'categoryorder':'total ascending'}, margin=dict(l=0, r=0, t=10, b=10))
    st.plotly_chart(fig1, width='stretch')

with col2:
    st.subheader("Corporate Portfolio Distribution")
    comp_df = get_data("SELECT company_name, COUNT(patent_id) as count FROM companies GROUP BY company_name ORDER BY count DESC LIMIT 8")
    fig2 = px.pie(
        comp_df, values='count', names='company_name', 
        hole=0.6,
        color_discrete_sequence=px.colors.sequential.Blues_r
    )
    fig2.update_layout(margin=dict(l=0, r=0, t=10, b=10))
    st.plotly_chart(fig2, width='stretch')

# 7. Trends
st.subheader("Annual Growth Trends")
trend_df = get_data("SELECT year, COUNT(patent_id) as count FROM patents GROUP BY year ORDER BY year ASC")
fig3 = px.line(
    trend_df, x='year', y='count', 
    markers=True,
    color_discrete_sequence=['#4da3ff']
)
fig3.update_traces(line=dict(width=4))
fig3.update_layout(margin=dict(l=0, r=0, t=10, b=10))
st.plotly_chart(fig3, width='stretch')

# 8. Data Explorer
st.subheader("Document Repository")
search_term = st.text_input("Filter repository by title or ID...", placeholder="Search...")

if search_term:
    search_df = get_data(f"SELECT patent_id, title, year FROM patents WHERE title LIKE '%{search_term}%' OR patent_id LIKE '%{search_term}%' LIMIT 50")
    st.dataframe(search_df, width='stretch', hide_index=True)
else:
    recent_df = get_data("SELECT patent_id, title, year FROM patents LIMIT 15")
    st.dataframe(recent_df, width='stretch', hide_index=True)