import streamlit as st
import pandas as pd
from datetime import datetime, date, time
from ui import load_css, topbar, section

# Sidkonfiguration
st.set_page_config(
    page_title="Formulär Test - UI Testlab",
    page_icon="📋",
    layout="wide"
)

# Ladda CSS och topbar
load_css()
topbar(active="Formulär Test")

# Session state för formulärdata
if 'submissions' not in st.session_state:
    st.session_state.submissions = []

# Huvudinnehåll
st.title("📋 Formulär & Input Test")
st.markdown("Alla typer av input-widgets och formulärhantering")

st.divider()

# ======================
# SEKTION 1: GRUNDLÄGGANDE INPUTS
# ======================
section("🎛️ Grundläggande Inputs", "Text, nummer och datum")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Text Input")
    text = st.text_input("Standard text", placeholder="Skriv något...")
    password = st.text_input("Lösenord", type="password")
    textarea = st.text_area("Text area", placeholder="Längre text här...")
    
    st.write(f"Du skrev: `{text}`")

with col2:
    st.subheader("Nummer Input")
    number = st.number_input("Nummer", min_value=0, max_value=1000, value=50, step=1)
    decimal = st.number_input("Decimal", min_value=0.0, max_value=100.0, value=25.5, step=0.1)
    
    st.write(f"Heltal: {number}")
    st.write(f"Decimal: {decimal:.2f}")

with col3:
    st.subheader("Datum & Tid")
    datum = st.date_input("Välj datum", value=date.today())
    tid = st.time_input("Välj tid", value=time(12, 0))
    
    st.write(f"Datum: {datum}")
    st.write(f"Tid: {tid}")

st.divider()

# ======================
# SEKTION 2: VAL & URVAL
# ======================
section("✅ Val & Urval", "Checkboxes, radio, selectbox och multiselect")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Checkbox & Radio")
    
    checkbox1 = st.checkbox("Checkbox 1", value=True)
    checkbox2 = st.checkbox("Checkbox 2")
    checkbox3 = st.checkbox("Checkbox 3")
    
    st.write("Markerade:", [i+1 for i, c in enumerate([checkbox1, checkbox2, checkbox3]) if c])
    
    st.write("---")
    
    radio = st.radio(
        "Välj ett alternativ",
        ["Option A", "Option B", "Option C"],
        index=0
    )
    st.write(f"Valt: {radio}")

with col2:
    st.subheader("Selectbox")
    
    selectbox1 = st.selectbox(
        "Standard selectbox",
        ["Alternativ 1", "Alternativ 2", "Alternativ 3"]
    )
    
    selectbox2 = st.selectbox(
        "Med index",
        ["Stockholm", "Göteborg", "Malmö", "Uppsala"],
        index=1
    )
    
    st.write(f"Val 1: {selectbox1}")
    st.write(f"Val 2: {selectbox2}")

with col3:
    st.subheader("Multiselect")
    
    multi = st.multiselect(
        "Välj flera",
        ["Apple", "Banana", "Cherry", "Date", "Elderberry"],
        default=["Apple", "Cherry"]
    )
    
    st.write(f"Antal valda: {len(multi)}")
    st.write("Valda:", multi)

st.divider()

# ======================
# SEKTION 3: SLIDERS
# ======================
section("🎚️ Sliders", "Olika typer av sliders och range-selectors")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Standard Sliders")
    
    slider1 = st.slider("Integer slider", 0, 100, 50)
    slider2 = st.slider("Float slider", 0.0, 10.0, 5.0, 0.1)
    slider3 = st.slider("Range slider", 0, 100, (25, 75))
    
    st.write(f"Integer: {slider1}")
    st.write(f"Float: {slider2:.1f}")
    st.write(f"Range: {slider3[0]} - {slider3[1]}")

with col2:
    st.subheader("Select Slider")
    
    select_slider1 = st.select_slider(
        "Text slider",
        options=["Mycket dålig", "Dålig", "OK", "Bra", "Mycket bra"],
        value="OK"
    )
    
    select_slider2 = st.select_slider(
        "Range select slider",
        options=["XS", "S", "M", "L", "XL", "XXL"],
        value=("S", "L")
    )
    
    st.write(f"Betyg: {select_slider1}")
    st.write(f"Storlekar: {select_slider2[0]} till {select_slider2[1]}")

st.divider()

# ======================
# SEKTION 4: FÄRG & FIL
# ======================
section("🎨 Färg & Fil", "Color picker och file uploader")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Color Picker")
    
    color = st.color_picker("Välj färg", "#1f3a8a")
    
    st.markdown(f"""
    <div style="background-color: {color}; padding: 40px; border-radius: 8px; text-align: center; color: white; font-weight: bold;">
        Din valda färg: {color}
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.subheader("File Uploader")
    
    uploaded_file = st.file_uploader(
        "Ladda upp fil",
        type=["csv", "xlsx", "txt", "pdf"],
        help="Välj en fil från din dator"
    )
    
    if uploaded_file is not None:
        st.success(f"✅ Fil uppladdad: {uploaded_file.name}")
        st.write(f"Storlek: {uploaded_file.size} bytes")
        st.write(f"Typ: {uploaded_file.type}")

st.divider()

# ======================
# SEKTION 5: KNAPPAR
# ======================
section("🔘 Knappar", "Olika typer av knappar och deras beteenden")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Standard Knappar")
    
    if st.button("Primary Button", type="primary"):
        st.toast("Primary button clicked! 🎉")
    
    if st.button("Secondary Button", type="secondary"):
        st.toast("Secondary button clicked!")
    
    if st.button("Disabled Button", disabled=True):
        pass

with col2:
    st.subheader("Link Button")
    
    st.link_button("Gå till Streamlit", "https://streamlit.io")
    st.link_button("Gå till GitHub", "https://github.com")

with col3:
    st.subheader("Download Button")
    
    csv_data = pd.DataFrame({
        'A': [1, 2, 3],
        'B': [4, 5, 6]
    }).to_csv(index=False)
    
    st.download_button(
        label="📥 Ladda ner CSV",
        data=csv_data,
        file_name="example.csv",
        mime="text/csv"
    )

st.divider()

# ======================
# SEKTION 6: KOMPLETT FORMULÄR
# ======================
section("📝 Komplett Formulär", "Ett större formulär med validering")

with st.form("registration_form", clear_on_submit=True):
    st.subheader("Registreringsformulär")
    
    col1, col2 = st.columns(2)
    
    with col1:
        firstname = st.text_input("Förnamn *", placeholder="Ange ditt förnamn")
        lastname = st.text_input("Efternamn *", placeholder="Ange ditt efternamn")
        email = st.text_input("Email *", placeholder="exempel@email.com")
        phone = st.text_input("Telefon", placeholder="070-123 45 67")
    
    with col2:
        birthdate = st.date_input("Födelsedatum *")
        city = st.selectbox("Stad *", ["Stockholm", "Göteborg", "Malmö", "Uppsala", "Annat"])
        country = st.selectbox("Land *", ["Sverige", "Norge", "Danmark", "Finland"])
        gender = st.radio("Kön", ["Man", "Kvinna", "Annat", "Vill ej ange"], horizontal=True)
    
    interests = st.multiselect(
        "Intressen",
        ["Sport", "Musik", "Konst", "Teknik", "Mat", "Resor", "Böcker"]
    )
    
    newsletter = st.checkbox("Jag vill prenumerera på nyhetsbrev")
    terms = st.checkbox("Jag godkänner villkoren *")
    
    comments = st.text_area("Kommentarer", placeholder="Eventuella kommentarer...")
    
    submitted = st.form_submit_button("Registrera", type="primary", use_container_width=True)
    
    if submitted:
        # Validering
        errors = []
        if not firstname: errors.append("Förnamn måste fyllas i")
        if not lastname: errors.append("Efternamn måste fyllas i")
        if not email or "@" not in email: errors.append("Giltig email måste anges")
        if not terms: errors.append("Du måste godkänna villkoren")
        
        if errors:
            for error in errors:
                st.error(f"❌ {error}")
        else:
            submission = {
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "firstname": firstname,
                "lastname": lastname,
                "email": email,
                "phone": phone,
                "birthdate": str(birthdate),
                "city": city,
                "country": country,
                "gender": gender,
                "interests": interests,
                "newsletter": newsletter,
                "comments": comments
            }
            st.session_state.submissions.append(submission)
            st.success("✅ Registrering genomförd!")
            st.balloons()

st.divider()

# ======================
# SEKTION 7: INSKICKADE FORMULÄR
# ======================
if st.session_state.submissions:
    section("📊 Inskickade Formulär", f"Totalt {len(st.session_state.submissions)} registreringar")
    
    df_submissions = pd.DataFrame(st.session_state.submissions)
    st.dataframe(df_submissions, use_container_width=True, hide_index=True)
    
    if st.button("🗑️ Rensa alla registreringar"):
        st.session_state.submissions = []
        st.rerun()

# Footer
st.caption("📋 Formulär Test - Streamlit UI Testlab")