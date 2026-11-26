import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Gestion des vulnérabilités",
    layout="wide"
)

st.title("Plateforme décisionnelle de gestion des vulnérabilités")

# Chargement du fichier Excel
df = pd.read_excel(
    "SCAN-RX-MON-AUTHENTIFI-T12026.xlsx",
    header=1
)

df = df.dropna(
    subset=["VULNERABILITES / POTENTIELLES VULN"]
)

# Détermination de la gravité
def get_severity(x):
    if str(x).startswith("C"):
        return "Critique"
    elif str(x).startswith("H"):
        return "Haut"
    elif str(x).startswith("M"):
        return "Moyen"
    else:
        return "Faible"

df["severity"] = df["ID"].apply(get_severity)

# KPI
st.subheader("Indicateurs")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Nombre total de vulnérabilités",
        len(df)
    )

with col2:
    st.metric(
        "Vulnérabilités critiques",
        len(df[df["severity"] == "Critique"])
    )

# Graphique
st.subheader("Répartition des vulnérabilités par sévérité")

severity_count = (
    df.groupby("severity")
    .size()
    .reset_index(name="count")
)

fig = px.bar(
    severity_count,
    x="severity",
    y="count",
    color="severity"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# Tableau
st.subheader("Liste des vulnérabilités")

table_df = pd.DataFrame()

table_df["Référence"] = df["ID"]
table_df["Vulnérabilité"] = df["VULNERABILITES / POTENTIELLES VULN"]
table_df["Gravité"] = df["severity"]

st.dataframe(
    table_df,
    use_container_width=True
)