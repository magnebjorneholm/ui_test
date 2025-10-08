import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import time
from ui import load_css, topbar, section, kpi, card, download_excel

# Sidkonfiguration
st.set_page_config(
    page_title="Streamlit UI Testlab",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Ladda CSS och topbar
load_css()
topbar(active="Home")

# Session state initiering
if 'counter' not in st.session_state:
    st.session_state.counter = 0
if 'data_loaded' not in st.session_state:
    st.session_state.data_loaded = False

# Cache-funktion för data
@st.cache_data
def load_sample_data():
    """Laddar exempel-data (simulerar långsam operation)"""
    time.sleep(0.5)  # Simulera laddning
    return pd.read_csv('sample_data.csv')

# Huvudinnehåll
st.title("🎨 Streamlit UI Testlab")
st.markdown("En komplett demonstration av alla UI-funktioner i Streamlit")

# ======================
# SEKTION 1: KPI-KORT
# ======================
section("📊 KPI-Kort & Metrics", "Olika sätt att visa nyckeltal")

col1, col2, col3, col4 = st.columns(4)

with col1:
    kpi("Totalt Värde", "127 456 kr", "↑ +12,5%", delta_positive=True)

with col2:
    kpi("Antal Produkter", "245", "↓ -3", delta_positive=False)

with col3:
    # Använd st.metric (inbyggd)
    st.metric(
        label="Genomsnitt",
        value="5 234 kr",
        delta="234 kr",
        delta_color="normal"
    )

with col4:
    st.metric(
        label="Status",
        value="98.5%",
        delta="-0.5%",
        delta_color="inverse"
    )

st.divider()

# ======================
# SEKTION 2: LAYOUT
# ======================
section("📐 Layout & Containers", "Columns, tabs, expanders och containers")

# Columns
st.subheader("Kolumner")
c1, c2, c3 = st.columns([2, 1, 1])
with c1:
    st.info("💡 Bred kolumn (2 enheter)")
with c2:
    st.success("✅ Smal kolumn (1 enhet)")
with c3:
    st.warning("⚠️ Smal kolumn (1 enhet)")

# Tabs
st.subheader("Flikar (Tabs)")
tab1, tab2, tab3 = st.tabs(["📈 Översikt", "📋 Data", "⚙️ Inställningar"])

with tab1:
    st.write("Innehåll i första fliken")
    st.line_chart(np.random.randn(20, 3))

with tab2:
    st.write("Innehåll i andra fliken")
    st.table(pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]}))

with tab3:
    st.write("Innehåll i tredje fliken")
    st.checkbox("Aktivera funktion X")

# Expander
st.subheader("Expanderbar Panel")
with st.expander("🔽 Klicka för att expandera"):
    st.write("Detta innehåll är dolt tills användaren expanderar panelen!")
    st.code("""
def hello_world():
    print("Hello from expanded section!")
    return "Welcome"
""", language="python")

# Container
st.subheader("Container")
container = st.container(border=True)
with container:
    st.write("Detta är ett container-element med border")
    st.button("Knapp i container")

st.divider()

# ======================
# SEKTION 3: TEXT & MARKUP
# ======================
section("📝 Text & Formatering", "Alla textformat och markup-alternativ")

col1, col2 = st.columns(2)

with col1:
    st.title("st.title() - Huvudrubrik")
    st.header("st.header() - Underrubrik")
    st.subheader("st.subheader() - Mindre rubrik")
    st.caption("st.caption() - Liten förklarande text")
    st.text("st.text() - Vanlig text")
    
with col2:
    st.markdown("**st.markdown()** - *Markdown* med ***formatering***")
    st.markdown("> Citat med markdown")
    st.code("print('st.code() - Kodblock')", language="python")
    st.latex(r"\int_{a}^{b} x^2 dx")
    st.json({"key": "value", "nummer": 123})

st.divider()

# ======================
# SEKTION 4: DATA & TABELLER
# ======================
section("📊 Data & Tabeller", "DataFrame, table och data_editor")

df = load_sample_data()

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("st.dataframe() - Interaktiv tabell")
    st.dataframe(
        df,
        use_container_width=True,
        height=250,
        hide_index=True
    )

with col2:
    st.subheader("st.table() - Statisk tabell")
    st.table(df.head(3))

st.subheader("st.data_editor() - Redigerbar tabell")
edited_df = st.data_editor(
    df.head(3),
    use_container_width=True,
    num_rows="dynamic",
    hide_index=True
)

download_excel(df, "sample_data.xlsx")

st.divider()

# ======================
# SEKTION 5: DIAGRAM
# ======================
section("📈 Diagram & Visualiseringar", "Olika typer av diagram")

# Skapa exempel-data
chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['A', 'B', 'C']
)

tab1, tab2, tab3, tab4 = st.tabs(["Linjediagram", "Stapeldiagram", "Plotly", "Kartdiagram"])

with tab1:
    st.line_chart(chart_data, use_container_width=True)

with tab2:
    st.bar_chart(chart_data, use_container_width=True)

with tab3:
    fig = px.scatter(
        df, x='värde', y='kategori',
        color='status', size='värde',
        title="Plotly Scatter Plot"
    )
    st.plotly_chart(fig, use_container_width=True)

with tab4:
    # Kart-data (Stockholm-området)
    map_data = pd.DataFrame({
        'lat': [59.3293, 59.3345, 59.3251],
        'lon': [18.0686, 18.0632, 18.0710]
    })
    st.map(map_data, use_container_width=True, zoom=12)

st.divider()

# ======================
# SEKTION 6: INPUT WIDGETS
# ======================
section("🎛️ Input Widgets", "Alla typer av formulärelement")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Knappar")
    if st.button("Standard knapp"):
        st.toast("Knapp klickad! 🎉")
    
    st.link_button("Länk-knapp", "https://streamlit.io")
    
    st.subheader("Val")
    st.checkbox("Checkbox")
    st.radio("Radio", ["Val 1", "Val 2", "Val 3"])
    st.selectbox("Selectbox", ["Option A", "Option B", "Option C"])

with col2:
    st.subheader("Multiselect & Sliders")
    st.multiselect("Multiselect", ["Apple", "Banana", "Cherry", "Date"])
    st.slider("Slider", 0, 100, 50)
    st.select_slider("Select slider", options=["Låg", "Medel", "Hög"])
    
    st.subheader("Text Input")
    st.text_input("Text input", placeholder="Skriv något...")
    st.text_area("Text area", placeholder="Längre text...")

with col3:
    st.subheader("Nummer & Datum")
    st.number_input("Number input", min_value=0, max_value=100, value=50)
    st.date_input("Date input")
    st.time_input("Time input")
    
    st.subheader("Övrigt")
    st.color_picker("Color picker", "#1f3a8a")
    st.file_uploader("File uploader", type=["csv", "xlsx"])

st.divider()

# ======================
# SEKTION 7: STATUS & FEEDBACK
# ======================
section("💬 Status & Feedback", "Meddelanden, spinner och progress")

col1, col2 = st.columns(2)

with col1:
    st.success("✅ Success meddelande")
    st.info("ℹ️ Info meddelande")
    st.warning("⚠️ Warning meddelande")
    st.error("❌ Error meddelande")

with col2:
    if st.button("Visa spinner"):
        with st.spinner("Laddar..."):
            time.sleep(2)
        st.success("Klar!")
    
    if st.button("Visa progress"):
        progress_bar = st.progress(0)
        for i in range(100):
            time.sleep(0.01)
            progress_bar.progress(i + 1)
        st.success("Progress klar!")

st.divider()

# ======================
# SEKTION 8: SESSION STATE & INTERAKTION
# ======================
section("🔄 Session State & Interaktion", "State management och omkörning")

col1, col2 = st.columns(2)

with col1:
    st.write(f"**Counter värde:** {st.session_state.counter}")
    
    if st.button("Öka counter"):
        st.session_state.counter += 1
        st.rerun()
    
    if st.button("Nollställ counter"):
        st.session_state.counter = 0
        st.rerun()

with col2:
    st.write("**Session State innehåll:**")
    st.json(dict(st.session_state))

st.divider()

# ======================
# SEKTION 9: FORMULÄR
# ======================
section("📋 Formulär", "st.form() för grupperad input")

with st.form("mitt_formulär"):
    st.write("Fyll i formuläret:")
    
    col1, col2 = st.columns(2)
    with col1:
        namn = st.text_input("Namn")
        email = st.text_input("Email")
    with col2:
        ålder = st.number_input("Ålder", min_value=0, max_value=120)
        stad = st.selectbox("Stad", ["Stockholm", "Göteborg", "Malmö"])
    
    meddelande = st.text_area("Meddelande")
    
    submitted = st.form_submit_button("Skicka formulär")
    if submitted:
        st.success(f"Formulär skickat! Hej {namn}!")
        st.json({
            "namn": namn,
            "email": email,
            "ålder": ålder,
            "stad": stad,
            "meddelande": meddelande
        })

st.divider()

# Footer
st.caption("🎨 Streamlit UI Testlab - Visar alla UI-funktioner från cheatsheet")
st.caption(f"Session ID: {id(st.session_state)} | Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")