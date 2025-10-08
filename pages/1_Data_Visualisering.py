import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt
from ui import load_css, topbar, section, kpi, filters_panel

# Sidkonfiguration
st.set_page_config(
    page_title="Data Visualisering - UI Testlab",
    page_icon="📊",
    layout="wide"
)

# Ladda CSS och topbar
load_css()
topbar(active="Data Visualisering")

# Cache-funktion för data
@st.cache_data
def load_data():
    return pd.read_csv('sample_data.csv')

# Ladda data
df = load_data()

# Huvudinnehåll
st.title("📊 Data Visualisering")
st.markdown("Avancerade diagram och interaktiva visualiseringar")

# Filterpanel i sidebar
filtered_df = filters_panel(df)

st.divider()

# ======================
# KPI-översikt
# ======================
section("📈 KPI-översikt", "Baserat på filtrerad data")

col1, col2, col3, col4 = st.columns(4)

with col1:
    total_value = filtered_df['värde'].sum()
    kpi("Totalt värde", f"{total_value:,.0f} kr", delta_positive=True)

with col2:
    count = len(filtered_df)
    kpi("Antal produkter", count)

with col3:
    avg_value = filtered_df['värde'].mean()
    kpi("Genomsnittsvärde", f"{avg_value:,.0f} kr")

with col4:
    aktiva = len(filtered_df[filtered_df['status'] == 'Aktiv'])
    kpi("Aktiva", f"{aktiva}/{count}")

st.divider()

# ======================
# Plotly-diagram
# ======================
section("📊 Plotly Diagram", "Interaktiva och responsiva visualiseringar")

tab1, tab2, tab3, tab4 = st.tabs(["Bar Chart", "Pie Chart", "Line Chart", "Scatter"])

with tab1:
    # Grupperad bar chart
    category_data = filtered_df.groupby('kategori')['värde'].sum().reset_index()
    fig = px.bar(
        category_data,
        x='kategori',
        y='värde',
        title="Totalt värde per kategori",
        color='kategori',
        text='värde'
    )
    fig.update_traces(texttemplate='%{text:,.0f} kr', textposition='outside')
    fig.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    # Pie chart
    fig = px.pie(
        category_data,
        values='värde',
        names='kategori',
        title="Fördelning per kategori",
        hole=0.4
    )
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

with tab3:
    # Line chart över tid
    df_sorted = filtered_df.sort_values('datum')
    df_sorted['kumulativ'] = df_sorted['värde'].cumsum()
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df_sorted['datum'],
        y=df_sorted['kumulativ'],
        mode='lines+markers',
        name='Kumulativt värde',
        line=dict(color='#1f3a8a', width=3)
    ))
    fig.update_layout(
        title="Kumulativt värde över tid",
        xaxis_title="Datum",
        yaxis_title="Värde (kr)",
        height=400
    )
    st.plotly_chart(fig, use_container_width=True)

with tab4:
    # Scatter plot
    fig = px.scatter(
        filtered_df,
        x='datum',
        y='värde',
        color='kategori',
        size='värde',
        hover_data=['produkt', 'status'],
        title="Produkter: värde över tid"
    )
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

st.divider()

# ======================
# Matplotlib-diagram
# ======================
section("🎨 Matplotlib Diagram", "Traditionell plotting-bibliotek")

col1, col2 = st.columns(2)

with col1:
    # Histogram
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(filtered_df['värde'], bins=15, color='#1f3a8a', alpha=0.7, edgecolor='black')
    ax.set_xlabel('Värde (kr)')
    ax.set_ylabel('Frekvens')
    ax.set_title('Histogram: Värdefördelning')
    ax.grid(axis='y', alpha=0.3)
    st.pyplot(fig)

with col2:
    # Box plot
    fig, ax = plt.subplots(figsize=(8, 5))
    category_values = [filtered_df[filtered_df['kategori'] == cat]['värde'].values 
                      for cat in filtered_df['kategori'].unique()]
    ax.boxplot(category_values, labels=filtered_df['kategori'].unique())
    ax.set_ylabel('Värde (kr)')
    ax.set_title('Box Plot: Värden per kategori')
    ax.grid(axis='y', alpha=0.3)
    plt.xticks(rotation=45)
    st.pyplot(fig)

st.divider()

# ======================
# Streamlit native charts
# ======================
section("⚡ Streamlit Native Charts", "Snabba inbyggda diagram")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Line Chart")
    # Skapa tidsseriedata
    chart_data = pd.DataFrame(
        np.random.randn(30, 3),
        columns=['Serie A', 'Serie B', 'Serie C']
    )
    st.line_chart(chart_data, height=300)

with col2:
    st.subheader("Area Chart")
    st.area_chart(chart_data, height=300)

st.divider()

# ======================
# Dataframe med styling
# ======================
section("📋 Stilad Dataframe", "DataFrame med conditional formatting")

st.subheader("Top 10 produkter efter värde")

# Styling function
def highlight_high_value(val):
    color = 'background-color: #dcfce7' if val > 5000 else ''
    return color

styled_df = filtered_df.nlargest(10, 'värde')[['produkt', 'kategori', 'värde', 'status']].style.applymap(
    highlight_high_value, subset=['värde']
).format({'värde': '{:,.0f} kr'})

st.dataframe(styled_df, use_container_width=True, hide_index=True)

st.divider()

# ======================
# Interaktiv filtering
# ======================
section("🔍 Interaktiv Filtering", "Filtrera data direkt i UI:t")

col1, col2, col3 = st.columns(3)

with col1:
    selected_categories = st.multiselect(
        "Filtrera kategorier",
        options=df['kategori'].unique(),
        default=df['kategori'].unique()
    )

with col2:
    selected_status = st.multiselect(
        "Filtrera status",
        options=df['status'].unique(),
        default=df['status'].unique()
    )

with col3:
    min_value = st.number_input("Minimivärde", min_value=0, value=0)

# Applicera filter
final_df = df[
    (df['kategori'].isin(selected_categories)) &
    (df['status'].isin(selected_status)) &
    (df['värde'] >= min_value)
]

st.write(f"**Visar {len(final_df)} av {len(df)} produkter**")
st.dataframe(final_df, use_container_width=True, hide_index=True, height=300)

# Footer
st.caption("📊 Data Visualisering - Streamlit UI Testlab")