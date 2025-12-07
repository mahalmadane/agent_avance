# app.py
import streamlit as st
import time
from agent_search import search_website

# Configuration de base
st.set_page_config(
    page_title="🔍 Recherche Web CrewAI",
    page_icon="🔍",
    layout="centered"
)

# Style minimal
st.markdown("""
<style>
    .stButton > button {
        width: 100%;
        background-color: #4CAF50;
        color: white;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Titre
st.title("🔍 Recherche Web avec CrewAI")
st.markdown("---")

# Formulaire de recherche
with st.form("recherche_form"):
    url = st.text_input(
        "🌐 Entrez l'URL du site web:",
        placeholder="https://example.com",
        help="Exemple: https://python.org"
    )
    
    submit = st.form_submit_button("🚀 Lancer la recherche")
    
# Traitement
if submit and url:
    # Vérification basique
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    
    # Indicateur de chargement
    with st.spinner("Recherche en cours..."):
        # Barre de progression
        progress_bar = st.progress(0)
        
        # Étapes simulées
        steps = [
            "🔍 Initialisation des agents...",
            "🌐 Analyse du site web...", 
            "🌍 Recherche internet...",
            "📊 Génération du rapport..."
        ]
        
        status_text = st.empty()
        
        try:
            # Simulation de progression
            for i, step in enumerate(steps):
                progress_bar.progress((i + 1) / len(steps))
                status_text.text(step)
                time.sleep(0.8)
            
            # Appel réel de la fonction
            result = search_website(url)
            
            # Afficher le résultat
            st.success("✅ Recherche terminée !")
            progress_bar.progress(1.0)
            time.sleep(0.5)
            
            # Résultats
            st.markdown("### 📄 Résultats de la recherche")
            st.markdown("---")
            
            # Afficher le texte brut
            with st.expander("📖 Voir le rapport complet", expanded=True):
                st.markdown(result)
            
            # Option de téléchargement
            st.download_button(
                label="💾 Télécharger le rapport",
                data=result,
                file_name=f"recherche_{url.replace('https://', '').replace('/', '_')}.md",
                mime="text/markdown"
            )
            
        except Exception as e:
            st.error(f"❌ Erreur: {str(e)}")
            st.info("Vérifie que les fichiers de config existent dans config/search/")

# Instructions
st.markdown("---")
st.markdown("📚 Instructions:")
st.markdown("1. Entrez l'URL du site web que vous souhaitez rechercher.")
st.markdown("2. Cliquez sur 'Lancer la recherche'.")
st.markdown("3. Attendez la fin de la recherche et voici vos résultats.")