import streamlit as st

st.set_page_config(page_title="INF232 App", page_icon="🎓", layout="wide")

# 🎨 STYLE
st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}
h1, h2, h3 {
    color: #2c3e50;
}
.stButton>button {
    background-color: #4CAF50;
    color: white;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# 🏠 TITRE
st.title("🎓 Système Intelligent de Gestion des Étudiants")

# 🧱 CARDS
col1, col2, col3 = st.columns(3)

with col1:
    st.info("📝 Collecte des données")

with col2:
    st.success("📊 Analyse des performances")

with col3:
    st.warning("📈 Visualisation graphique")

st.markdown("---")

# 📌 DESCRIPTION
st.markdown("""
## 📌 Présentation

Cette application permet de collecter, gérer et analyser les données des étudiants.

### ⚙️ Fonctionnalités :
- Saisie des étudiants
- Analyse des notes
- Graphiques dynamiques
- Classement automatique

### 🎯 Objectif :
Projet TP INF232 EC2 - Analyse de données
""")

st.info("Utilisez le menu à gauche pour naviguer entre les pages.")