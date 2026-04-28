import streamlit as st

st.set_page_config(page_title="Portfolio", layout="wide")

# Sidebar
st.sidebar.title("Portfolio")
page = st.sidebar.radio("Navigation", [
    "Accueil", "À propos", "Compétences", "Projets", "Contact", "Adresse"
])

# ---------------- ACCUEIL ----------------
if page == "Accueil":
    col1, col2 = st.columns([1, 2])

    with col1:
        st.image("photo.jpeg", width=500)

    with col2:
        st.title("Bonjour, je suis Assane Cissé")
        st.subheader("Technicien supérieur en Géomatique | SIG | Télédétection")
        st.write("Passionné par la cartographie numérique et l’analyse spatiale.")

    st.write("---")

    col3, col4, col5 = st.columns(3)
    col3.metric("Projets", "2+")
    col4.metric("Compétences", "8+")
    col5.metric("Motivation", "100%")

# ---------------- A PROPOS ----------------
elif page == "À propos":
    st.title("À propos de moi")

    st.write("""
    Je suis technicien supérieur en géomatique spécialisé en SIG, télédétection et analyse spatiale.
    Je m'intéresse à la cartographie, à l'analyse des données spatiales et à la gestion des territoires.
    """)

# ---------------- COMPETENCES ----------------
elif page == "Compétences":
    st.title("Compétences")

    st.subheader("Techniques")
    st.write("- QGIS")
    st.write("- ArcGIS")
    st.write("- PostGIS")
    st.write("- Python")

    st.subheader("Transversales")
    st.write("- Travail en équipe")
    st.write("- Analyse")
    st.write("- Communication")

# ---------------- PROJETS ----------------
elif page == "Projets":
    st.title("Projets")

    st.subheader("Cartographie de l’occupation du sol")
    st.write("Classification des zones urbaines et végétation")

    st.subheader("Analyse des zones inondables")
    st.write("Modélisation SIG pour les risques d’inondation à Thiès")

# ---------------- CONTACT ----------------
elif page == "Contact":
    st.title("Contact")
    st.write("Email : cisseassane1507@gmail.com")
    st.write("Téléphone : +221 77 777 77 77")

# ---------------- ADRESSE ----------------
elif page == "Adresse":
    st.title("Adresse")
    st.write("Adresse : Thiès, Sénégal")