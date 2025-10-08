import streamlit as st
from typing import Optional, Callable
import pandas as pd
from io import BytesIO

def load_css(path: str = "styles.css"):
    """Laddar CSS-fil för styling"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        st.warning(f"CSS-fil '{path}' hittades inte")

def topbar(active: str = "Home"):
    """Skapar en fast topbar med navigation"""
    nav = [
        ("Home", "/"),
        ("Data Visualisering", "/Data_Visualisering"),
        ("Formulär Test", "/Formulär_Test")
    ]
    
    links = "".join([
        f'<a class="{"active" if label==active else ""}" href="{href}">{label}</a>'
        for label, href in nav
    ])
    
    st.markdown(f"""
    <div class="topbar">
      <div class="brand">🎨 Streamlit UI Testlab</div>
      <nav class="topnav">{links}</nav>
    </div>
    """, unsafe_allow_html=True)

def section(title: str, subtitle: Optional[str] = None):
    """Skapar en tydlig sektion med titel och valfri undertitel"""
    st.markdown(f'<div class="section-header"><h2>{title}</h2></div>', unsafe_allow_html=True)
    if subtitle:
        st.caption(subtitle)

def card(body: Callable):
    """Wrapper för innehåll i ett stilat kort"""
    st.markdown('<div class="card">', unsafe_allow_html=True)
    body()
    st.markdown("</div>", unsafe_allow_html=True)

def kpi(label: str, value, delta: Optional[str] = None, delta_positive: bool = True):
    """Visar ett KPI-kort med värde och optional delta"""
    delta_class = "positive" if delta_positive else "negative"
    delta_html = f'<div class="kpi-delta {delta_class}">{delta}</div>' if delta else ""
    
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{value}</div>
        {delta_html}
    </div>
    """, unsafe_allow_html=True)

def download_excel(df: pd.DataFrame, filename: str = "data.xlsx"):
    """Skapar en Excel-nedladdningsknapp för en DataFrame"""
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Data')
    
    st.download_button(
        label="📥 Ladda ner Excel",
        data=output.getvalue(),
        file_name=filename,
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

def filters_panel(df: pd.DataFrame) -> pd.DataFrame:
    """Skapar en filterpanel i sidebar och returnerar filtrerad DataFrame"""
    st.sidebar.header("🔍 Filter")
    
    # Exempel på olika filter
    if 'kategori' in df.columns:
        kategorier = st.sidebar.multiselect(
            "Välj kategorier",
            options=df['kategori'].unique(),
            default=df['kategori'].unique()
        )
        df = df[df['kategori'].isin(kategorier)]
    
    if any(col in df.columns for col in ['värde', 'belopp', 'pris']):
        num_col = [col for col in ['värde', 'belopp', 'pris'] if col in df.columns][0]
        min_val, max_val = float(df[num_col].min()), float(df[num_col].max())
        värde_range = st.sidebar.slider(
            f"{num_col.capitalize()} intervall",
            min_val, max_val, (min_val, max_val)
        )
        df = df[(df[num_col] >= värde_range[0]) & (df[num_col] <= värde_range[1])]
    
    return df