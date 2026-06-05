import streamlit as st
import pandas as pd
import plotly.express as px

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("covid.csv")
    df["date"] = pd.to_datetime(df["date"])
    return df

df = load_data()

# Title
st.title("🌍 COVID-19 Data Dashboard")
st.write("This dashboard shows COVID-19 cases and deaths trends by country using data from Our World in Data.")

# Sidebar for country selection
countries = df["location"].unique()
country = st.sidebar.selectbox("Select Country", sorted(countries))

# Filter data
country_df = df[df["location"] == country]

# KPIs
total_cases = int(country_df["total_cases"].max())
total_deaths = int(country_df["total_deaths"].max())

col1, col2 = st.columns(2)
col1.metric("Total Cases", f"{total_cases:,}")
col2.metric("Total Deaths", f"{total_deaths:,}")

# Charts
fig = px.line(country_df, x="date", y="total_cases", title="Cases Over Time")
st.plotly_chart(fig, use_container_width=True)

fig2 = px.line(country_df, x="date", y="total_deaths", title="Deaths Over Time", color_discrete_sequence=["red"])
st.plotly_chart(fig2, use_container_width=True)

# Download CSV (fixed)
csv_bytes = country_df.to_csv(index=False).encode('utf-8')
st.download_button(
    label="📥 Download Country Data",
    data=csv_bytes,
    file_name=f"{country}_covid.csv",
    mime='text/csv'
)
