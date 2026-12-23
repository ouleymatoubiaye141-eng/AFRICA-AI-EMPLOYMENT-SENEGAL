st.markdown("""
<style>

/* IDENTITE VISUELLE */
:root {
    --primary: #087F5B;
    --dark: #102A43;
    --background: #F4F7FA;
    --muted: #64748B;
}

.stApp {
    background-color: var(--background);
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* TITRES */
.main-title {
    font-size: 2.2rem;
    font-weight: 850;
    color: var(--dark);
    letter-spacing: -1px;
}

.subtitle {
    color: var(--muted);
    font-size: 1rem;
    margin-top: 5px;
}

/* PRESENTATION */
.notice {
    background: linear-gradient(120deg, #E2F5EE, #FFFFFF);
    padding: 18px;
    border-radius: 12px;
    border-left: 5px solid var(--primary);
    margin: 20px 0;
    color: var(--dark);
}

/* CARTES STATISTIQUES */
[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 3px 12px rgba(16, 42, 67, 0.05);
}

[data-testid="stMetricLabel"] {
    color: var(--muted);
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: var(--primary);
    font-weight: 800;
}

/* ONGLETS */
.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
    border-bottom: 1px solid #DCE4EC;
}

.stTabs [data-baseweb="tab"] {
    height: 55px;
    font-weight: 650;
    color: var(--dark);
}

/* BOUTONS */
.stButton > button,
.stDownloadButton > button {
    background-color: var(--primary);
    color: white;
    border-radius: 9px;
    border: none;
    padding: 10px 18px;
    font-weight: 650;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background-color: var(--dark);
    color: white;
}

/* TABLEAUX */
[data-testid="stDataFrame"] {
    border-radius: 10px;
    overflow: hidden;
}

/* BARRE LATERALE */
[data-testid="stSidebar"] {
    background-color: #102A43;
}

[data-testid="stSidebar"] * {
    color: white;
}

/* SEPARATEURS */
hr {
    border-color: #DCE4EC;
}

</style>
""", unsafe_allow_html=True)