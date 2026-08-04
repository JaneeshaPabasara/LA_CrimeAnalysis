import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
import plotly.graph_objects as go
import folium
from streamlit_folium import st_folium

# Streamlit page configuration
st.set_page_config(page_title="LA Crime Analytics", layout="wide")

# Data loading functions with caching
@st.cache_data
def load_data():
    conn = sqlite3.connect('data/clean/crime_clean.db')
    df = pd.read_sql("SELECT * FROM crime_geo", conn)
    conn.close()
    df['DATE OCC'] = pd.to_datetime(df['DATE OCC'])
    df['hour'] = df['TIME OCC'] // 100
    df['dow'] = df['DATE OCC'].dt.day_name()
    df['year'] = df['DATE OCC'].dt.year
    return df

# Load geographic data
@st.cache_data
def load_geo():
    return pd.read_csv('data/clean/crime_geo.csv').sample(n=10000, random_state=42)

df = load_data()

# Sidebar filters
with st.sidebar:
    st.title("Filters")
    years = sorted(df['year'].dropna().unique())
    selected_years = st.multiselect("Year", years, default=years)
    areas = sorted(df['AREA NAME'].dropna().unique())
    selected_areas = st.multiselect("Area", areas, default=areas)
    top_crimes = df['Crm Cd Desc'].value_counts().head(15).index.tolist()
    selected_crimes = st.multiselect("Crime Type", top_crimes, default=top_crimes)

filtered = df[
    df['year'].isin(selected_years) &
    df['AREA NAME'].isin(selected_areas) &
    df['Crm Cd Desc'].isin(selected_crimes)
]

# Title
st.title("LA Crime Analytics Dashboard (2020–2024)")
st.caption(f"Showing {len(filtered):,} incidents based on current filters")

# KPI cards
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Incidents", f"{len(filtered):,}")
col2.metric("Top Area", filtered['AREA NAME'].value_counts().idxmax() if len(filtered) > 0 else "-")
col3.metric("Top Crime", filtered['Crm Cd Desc'].value_counts().index[0][:30] if len(filtered) > 0 else "-")
col4.metric("Clearance Rate",
    f"{100 * (filtered['Status Desc'] != 'Invest Cont').sum() / len(filtered):.1f}%" if len(filtered) > 0 else "-")

st.divider()

# Row 1: Monthly trend + Crime type bar
col_left, col_right = st.columns([2, 1])

with col_left:
    st.subheader("Monthly Crime Trend")
    monthly = filtered.resample('ME', on='DATE OCC').size().reset_index()
    monthly.columns = ['Month', 'Incidents']
    fig1 = px.line(monthly, x='Month', y='Incidents', markers=True)
    fig1.update_layout(margin=dict(t=10, b=10))
    st.plotly_chart(fig1, use_container_width=True)

with col_right:
    st.subheader("Top 10 Crime Types")
    top10 = filtered['Crm Cd Desc'].value_counts().head(10).reset_index()
    top10.columns = ['Crime', 'Count']
    fig2 = px.bar(top10, x='Count', y='Crime', orientation='h',
                  color='Count', color_continuous_scale='Reds')
    fig2.update_layout(margin=dict(t=10, b=10), showlegend=False,
                       yaxis=dict(autorange='reversed'))
    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# Row 2: Heatmap + Map
col_left2, col_right2 = st.columns([1, 1])

with col_left2:
    st.subheader("Crime by Hour & Day of Week")
    day_order = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
    pivot = filtered.pivot_table(index='dow', columns='hour',
                                  values='DR_NO', aggfunc='count')
    pivot = pivot.reindex(day_order)
    fig3 = px.imshow(pivot, color_continuous_scale='YlOrRd',
                     labels=dict(x="Hour of Day", y="Day", color="Incidents"),
                     aspect='auto')
    fig3.update_layout(margin=dict(t=10, b=10))
    st.plotly_chart(fig3, use_container_width=True)

with col_right2:
    st.subheader("Crime Locations (10k sample)")
    geo = load_geo()
    m = folium.Map(location=[34.05, -118.25], zoom_start=10, tiles='CartoDB positron')
    from folium.plugins import HeatMap
    heat_data = geo[['LAT', 'LON']].dropna().values.tolist()
    HeatMap(heat_data, radius=8, blur=10).add_to(m)
    st_folium(m, width=600, height=400)

st.divider()

# Row 3: Crimes by area
st.subheader("Total Incidents by Area")
area_counts = filtered['AREA NAME'].value_counts().reset_index()
area_counts.columns = ['Area', 'Incidents']
fig4 = px.bar(area_counts, x='Area', y='Incidents',
               color='Incidents', color_continuous_scale='Blues')
fig4.update_layout(margin=dict(t=10, b=10))
st.plotly_chart(fig4, use_container_width=True)

st.divider()

# Row 4: Clearance rate by area + by crime type
st.subheader("Clearance Rate Breakdown")
col_left4, col_right4 = st.columns(2)

with col_left4:
    st.caption("By Area (worst to best)")
    clearance_area = filtered.groupby('AREA NAME')['Status Desc'].apply(
        lambda s: 100 * (s != 'Invest Cont').sum() / len(s)
    ).reset_index(name='Clearance Rate').sort_values('Clearance Rate')
    fig5 = px.bar(clearance_area, x='Clearance Rate', y='AREA NAME', orientation='h',
                  color='Clearance Rate', color_continuous_scale='RdYlGn',
                  labels={'AREA NAME': 'Area'})
    fig5.update_layout(margin=dict(t=10, b=10), showlegend=False)
    st.plotly_chart(fig5, use_container_width=True)

with col_right4:
    st.caption("By Crime Type — Top 10 (worst to best)")
    top_crime_types = filtered['Crm Cd Desc'].value_counts().head(10).index
    crime_subset = filtered[filtered['Crm Cd Desc'].isin(top_crime_types)]
    clearance_crime = crime_subset.groupby('Crm Cd Desc')['Status Desc'].apply(
        lambda s: 100 * (s != 'Invest Cont').sum() / len(s)
    ).reset_index(name='Clearance Rate').sort_values('Clearance Rate')
    fig6 = px.bar(clearance_crime, x='Clearance Rate', y='Crm Cd Desc', orientation='h',
                  color='Clearance Rate', color_continuous_scale='RdYlGn',
                  labels={'Crm Cd Desc': 'Crime Type'})
    fig6.update_layout(margin=dict(t=10, b=10), showlegend=False)
    st.plotly_chart(fig6, use_container_width=True)