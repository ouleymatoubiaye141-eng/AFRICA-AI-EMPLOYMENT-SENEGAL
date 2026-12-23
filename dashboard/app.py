from pathlib import Path

import pandas as pd
import streamlit as st


# ============================================================
# 1. CONFIGURATION
# ============================================================

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "intermediaire"

st.set_page_config(
    page_title="AFRICA AI EMPLOYMENT | Sénégal",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# 2. STYLE CSS
# ============================================================

st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
        }

        .stApp {
            background-color: #F4F7FA;
        }

        [data-testid="stSidebar"] {
            background-color: #102A43;
        }

        [data-testid="stSidebar"] * {
            color: white !important;
        }

        .main-title {
            font-size: 32px;
            font-weight: 800;
            color: #102A43;
            margin-bottom: 5px;
        }

        .subtitle {
            color: #627D98;
            font-size: 15px;
            margin-bottom: 25px;
        }

        .section-title {
            color: #102A43;
            font-size: 23px;
            font-weight: 700;
            margin-top: 20px;
            margin-bottom: 15px;
        }

        .metric-card {
            background: white;
            padding: 22px;
            border-radius: 12px;
            border-left: 5px solid #087F5B;
            box-shadow: 0 2px 10px rgba(16, 42, 67, 0.06);
        }

        .metric-label {
            color: #627D98;
            font-size: 13px;
            font-weight: 600;
        }

        .metric-value {
            color: #102A43;
            font-size: 28px;
            font-weight: 800;
            margin-top: 8px;
        }

        .info-box {
            background: #E8F5F0;
            border-left: 4px solid #087F5B;
            padding: 15px;
            border-radius: 7px;
            color: #102A43;
            margin: 15px 0;
        }

        .warning-box {
            background: #FFF4E5;
            border-left: 4px solid #E09F3E;
            padding: 15px;
            border-radius: 7px;
            color: #7C4A03;
            margin: 15px 0;
        }

        h1, h2, h3 {
            color: #102A43;
        }

        footer {
            visibility: hidden;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# 3. FONCTIONS
# ============================================================

@st.cache_data
def load_data(filename):
    file_path = DATA / filename

    if not file_path.exists():
        return pd.DataFrame()

    try:
        return pd.read_csv(file_path, low_memory=False)
    except Exception as error:
        st.error(f"Erreur de lecture de {filename} : {error}")
        return pd.DataFrame()


def show_missing_file(filename):
    st.warning(
        f"Le fichier {filename} est introuvable dans "
        "data/intermediaire/."
    )


def show_metric(label, value):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def find_column(df, possible_names):
    for name in possible_names:
        if name in df.columns:
            return name
    return None


# ============================================================
# 4. CHARGEMENT DES DONNÉES
# ============================================================

indicateurs = load_data("indicateurs_nationaux.csv")
emploi = load_data("taux_emploi_groupes.csv")
chomage = load_data("taux_chomage_groupes.csv")
neet = load_data("taux_neet_groupes.csv")

professions = load_data("base_professions_exposition.csv")
exposition = load_data("repartition_exposition_oit.csv")
top_professions = load_data("top_10_professions_exposition_oit.csv")


# ============================================================
# 5. EN-TÊTE
# ============================================================

st.markdown(
    """
    <div class="main-title">
        AFRICA AI EMPLOYMENT — SÉNÉGAL
    </div>

    <div class="subtitle">
        Analyse statistique de l'exposition des métiers à
        l'intelligence artificielle et étude des transformations
        potentielles de l'emploi au Sénégal.
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# 6. NAVIGATION
# ============================================================

st.sidebar.markdown(
    """
    <h2 style="color:white;">AFRICA AI</h2>
    <p style="color:#BCCCDC;">EMPLOYMENT SENEGAL</p>
    """,
    unsafe_allow_html=True,
)

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Accueil",
        "Situation de l'emploi",
        "Exposition à l'IA",
        "Explorateur des métiers",
        "Méthodologie",
    ],
)

st.sidebar.markdown("---")

st.sidebar.info(
    "Projet de recherche statistique consacré aux "
    "transformations potentielles du marché du travail "
    "sénégalais face à l'intelligence artificielle."
)


# ============================================================
# 7. ACCUEIL
# ============================================================

if page == "Accueil":

    st.markdown(
        "<div class='section-title'>Vue générale du projet</div>",
        unsafe_allow_html=True,
    )

    st.write(
        """
        Ce tableau de bord présente une analyse statistique de
        l'exposition des métiers à l'intelligence artificielle
        et des transformations potentielles des compétences
        professionnelles au Sénégal.
        """
    )

    st.markdown(
        """
        <div class="info-box">
            <strong>Question de recherche :</strong><br>
            Dans quelle mesure l'intelligence artificielle
            pourrait-elle transformer les métiers et les
            compétences professionnelles au Sénégal ?
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        "<div class='section-title'>Indicateurs nationaux</div>",
        unsafe_allow_html=True,
    )

    if not indicateurs.empty:

        valeur_col = find_column(
            indicateurs,
            ["valeur", "Valeur"]
        )

        nom_col = find_column(
            indicateurs,
            ["indicateur", "Indicateur"]
        )

        unite_col = find_column(
            indicateurs,
            ["unite", "unité", "Unite"]
        )

        if valeur_col and nom_col:

            temp = indicateurs.copy()

            temp[valeur_col] = pd.to_numeric(
                temp[valeur_col],
                errors="coerce"
            )

            mots_cles = [
                "emploi",
                "chômage",
                "neet",
                "population",
            ]

            selection = temp[
                temp[nom_col].astype(str).str.lower().apply(
                    lambda x: any(mot in x for mot in mots_cles)
                )
            ].head(4)

            if not selection.empty:

                colonnes = st.columns(len(selection))

                for i, (_, row) in enumerate(selection.iterrows()):

                    valeur = row[valeur_col]
                    unite = ""

                    if unite_col and pd.notna(row[unite_col]):
                        unite = f" {row[unite_col]}"

                    if pd.notna(valeur):
                        affiche = f"{valeur:g}{unite}"
                    else:
                        affiche = "N/D"

                    with colonnes[i]:
                        show_metric(
                            str(row[nom_col]),
                            affiche
                        )

        else:
            st.dataframe(
                indicateurs,
                use_container_width=True
            )

    else:
        show_missing_file("indicateurs_nationaux.csv")

    st.markdown(
        "<div class='section-title'>Exposition des métiers à l'IA</div>",
        unsafe_allow_html=True,
    )

    if not exposition.empty:

        categorie_col = find_column(
            exposition,
            ["Categorie", "Catégorie", "categorie"]
        )

        pourcentage_col = find_column(
            exposition,
            ["Pourcentage", "pourcentage"]
        )

        if categorie_col and pourcentage_col:

            graphique = exposition.copy()

            graphique[pourcentage_col] = pd.to_numeric(
                graphique[pourcentage_col],
                errors="coerce"
            )

            graphique = graphique.dropna(
                subset=[pourcentage_col]
            )

            graphique = graphique.set_index(categorie_col)

            st.bar_chart(
                graphique[pourcentage_col],
                use_container_width=True
            )

            st.dataframe(
                exposition,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.dataframe(
                exposition,
                use_container_width=True
            )

    else:
        show_missing_file("repartition_exposition_oit.csv")

    st.markdown(
        """
        <div class="warning-box">
            Attention : l'exposition d'un métier à l'intelligence
            artificielle ne signifie pas automatiquement sa
            disparition. Elle peut aussi correspondre à une
            transformation des tâches et des compétences.
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# 8. SITUATION DE L'EMPLOI
# ============================================================

elif page == "Situation de l'emploi":

    st.markdown(
        "<div class='section-title'>Situation de l'emploi au Sénégal</div>",
        unsafe_allow_html=True,
    )

    st.write(
        """
        Cette section présente les indicateurs nationaux
        disponibles sur l'emploi, le chômage et les jeunes
        qui ne sont ni en emploi, ni en études, ni en formation.
        """
    )

    st.subheader("Indicateurs nationaux")

    if not indicateurs.empty:
        st.dataframe(
            indicateurs,
            use_container_width=True,
            hide_index=True
        )
    else:
        show_missing_file("indicateurs_nationaux.csv")

    # Taux d'emploi
    st.subheader("Taux d'emploi selon les groupes")

    if not emploi.empty:

        dimension_col = find_column(
            emploi,
            ["dimension", "Dimension"]
        )

        modalite_col = find_column(
            emploi,
            ["modalite", "modalité", "Modalite"]
        )

        valeur_col = find_column(
            emploi,
            ["valeur", "Valeur"]
        )

        if dimension_col and modalite_col and valeur_col:

            temp = emploi.copy()

            temp[valeur_col] = pd.to_numeric(
                temp[valeur_col],
                errors="coerce"
            )

            dimensions = sorted(
                temp[dimension_col].dropna().astype(str).unique()
            )

            dimension = st.selectbox(
                "Choisir une dimension",
                dimensions,
                key="emploi_dimension"
            )

            donnees = temp[
                temp[dimension_col].astype(str) == dimension
            ].dropna(subset=[valeur_col])

            if not donnees.empty:
                st.bar_chart(
                    donnees.set_index(modalite_col)[valeur_col],
                    use_container_width=True
                )

            st.dataframe(
                donnees,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.dataframe(emploi, use_container_width=True)

    else:
        show_missing_file("taux_emploi_groupes.csv")

    # Taux de chômage
    st.subheader("Taux de chômage selon les groupes")

    if not chomage.empty:

        dimension_col = find_column(
            chomage,
            ["dimension", "Dimension"]
        )

        modalite_col = find_column(
            chomage,
            ["modalite", "modalité", "Modalite"]
        )

        valeur_col = find_column(
            chomage,
            ["valeur", "Valeur"]
        )

        if dimension_col and modalite_col and valeur_col:

            temp = chomage.copy()

            temp[valeur_col] = pd.to_numeric(
                temp[valeur_col],
                errors="coerce"
            )

            dimensions = sorted(
                temp[dimension_col].dropna().astype(str).unique()
            )

            dimension = st.selectbox(
                "Choisir une dimension",
                dimensions,
                key="chomage_dimension"
            )

            donnees = temp[
                temp[dimension_col].astype(str) == dimension
            ].dropna(subset=[valeur_col])

            if not donnees.empty:
                st.bar_chart(
                    donnees.set_index(modalite_col)[valeur_col],
                    use_container_width=True
                )

            st.dataframe(
                donnees,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.dataframe(chomage, use_container_width=True)

    else:
        show_missing_file("taux_chomage_groupes.csv")

    # NEET
    st.subheader("Jeunes NEET")

    if not neet.empty:

        dimension_col = find_column(
            neet,
            ["dimension", "Dimension"]
        )

        modalite_col = find_column(
            neet,
            ["modalite", "modalité", "Modalite"]
        )

        valeur_col = find_column(
            neet,
            ["valeur", "Valeur"]
        )

        if dimension_col and modalite_col and valeur_col:

            temp = neet.copy()

            temp[valeur_col] = pd.to_numeric(
                temp[valeur_col],
                errors="coerce"
            )

            dimensions = sorted(
                temp[dimension_col].dropna().astype(str).unique()
            )

            dimension = st.selectbox(
                "Choisir une dimension",
                dimensions,
                key="neet_dimension"
            )

            donnees = temp[
                temp[dimension_col].astype(str) == dimension
            ].dropna(subset=[valeur_col])

            if not donnees.empty:
                st.bar_chart(
                    donnees.set_index(modalite_col)[valeur_col],
                    use_container_width=True
                )

            st.dataframe(
                donnees,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.dataframe(neet, use_container_width=True)

    else:
        show_missing_file("taux_neet_groupes.csv")


# ============================================================
# 9. EXPOSITION À L'IA
# ============================================================

elif page == "Exposition à l'IA":

    st.markdown(
        "<div class='section-title'>Exposition des métiers à l'IA</div>",
        unsafe_allow_html=True,
    )

    st.write(
        """
        Cette section présente la répartition des professions
        selon les catégories d'exposition à l'intelligence
        artificielle utilisées dans notre analyse.
        """
    )

    if not exposition.empty:

        categorie_col = find_column(
            exposition,
            ["Categorie", "Catégorie", "categorie"]
        )

        nombre_col = find_column(
            exposition,
            ["Nombre_professions", "nombre_professions"]
        )

        pourcentage_col = find_column(
            exposition,
            ["Pourcentage", "pourcentage"]
        )

        if categorie_col and pourcentage_col:

            temp = exposition.copy()

            temp[pourcentage_col] = pd.to_numeric(
                temp[pourcentage_col],
                errors="coerce"
            )

            temp = temp.dropna(subset=[pourcentage_col])

            st.subheader("Pourcentage des professions par catégorie")

            st.bar_chart(
                temp.set_index(categorie_col)[pourcentage_col],
                use_container_width=True
            )

            if nombre_col:
                temp[nombre_col] = pd.to_numeric(
                    temp[nombre_col],
                    errors="coerce"
                )

                st.subheader("Nombre de professions par catégorie")

                st.bar_chart(
                    temp.set_index(categorie_col)[nombre_col],
                    use_container_width=True
                )

            st.dataframe(
                exposition,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.dataframe(
                exposition,
                use_container_width=True
            )

    else:
        show_missing_file("repartition_exposition_oit.csv")

    st.subheader("Les 10 professions les plus exposées")

    if not top_professions.empty:

        score_col = find_column(
            top_professions,
            ["exposition_moyenne_oit", "exposition_moyenne"]
        )

        titre_col = find_column(
            top_professions,
            ["Title", "title", "profession"]
        )

        if score_col and titre_col:

            temp = top_professions.copy()

            temp[score_col] = pd.to_numeric(
                temp[score_col],
                errors="coerce"
            )

            temp = temp.dropna(subset=[score_col])

            temp = temp.sort_values(
                score_col,
                ascending=False
            )

            st.bar_chart(
                temp.set_index(titre_col)[score_col],
                use_container_width=True
            )

        st.dataframe(
            top_professions,
            use_container_width=True,
            hide_index=True
        )

    else:
        show_missing_file("top_10_professions_exposition_oit.csv")

    st.markdown(
        """
        <div class="warning-box">
            Les scores d'exposition représentent une mesure
            d'exposition des tâches ou professions à l'IA.
            Ils ne représentent pas un pourcentage de travailleurs
            qui vont perdre leur emploi.
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# 10. EXPLORATEUR DES MÉTIERS
# ============================================================

elif page == "Explorateur des métiers":

    st.markdown(
        "<div class='section-title'>Explorateur des professions</div>",
        unsafe_allow_html=True,
    )

    st.write(
        """
        Recherchez une profession et explorez son niveau
        d'exposition à l'intelligence artificielle.
        """
    )

    if not professions.empty:

        titre_col = find_column(
            professions,
            ["Title", "title", "profession"]
        )

        score_col = find_column(
            professions,
            ["exposition_moyenne_oit", "exposition_moyenne"]
        )

        categorie_col = find_column(
            professions,
            ["categorie_exposition_oit", "categorie_exposition"]
        )

        if titre_col:

            recherche = st.text_input(
                "Rechercher une profession",
                placeholder="Exemple : Data Entry Keyers..."
            )

            donnees = professions.copy()

            if recherche:
                donnees = donnees[
                    donnees[titre_col].astype(str).str.contains(
                        recherche,
                        case=False,
                        na=False
                    )
                ]

            if categorie_col:

                categories = sorted(
                    donnees[categorie_col].dropna().astype(str).unique()
                )

                choix = st.multiselect(
                    "Filtrer par catégorie d'exposition",
                    categories,
                    default=categories
                )

                donnees = donnees[
                    donnees[categorie_col].astype(str).isin(choix)
                ]

            if score_col:

                donnees[score_col] = pd.to_numeric(
                    donnees[score_col],
                    errors="coerce"
                )

                col1, col2 = st.columns(2)

                with col1:
                    score_min = st.number_input(
                        "Score minimum",
                        min_value=0.0,
                        max_value=1.0,
                        value=0.0,
                        step=0.05
                    )

                with col2:
                    score_max = st.number_input(
                        "Score maximum",
                        min_value=0.0,
                        max_value=1.0,
                        value=1.0,
                        step=0.05
                    )

                donnees = donnees[
                    donnees[score_col].between(score_min, score_max)
                ]

            st.write(
                f"Nombre de professions trouvées : {len(donnees)}"
            )

            st.dataframe(
                donnees,
                use_container_width=True,
                hide_index=True
            )

            csv = donnees.to_csv(
                index=False
            ).encode("utf-8-sig")

            st.download_button(
                label="Télécharger les résultats en CSV",
                data=csv,
                file_name="professions_filtrees.csv",
                mime="text/csv"
            )

            if not donnees.empty:

                st.subheader("Détail d'une profession")

                liste = (
                    donnees[titre_col]
                    .dropna()
                    .astype(str)
                    .unique()
                    .tolist()
                )

                selection = st.selectbox(
                    "Sélectionner une profession",
                    liste
                )

                detail = donnees[
                    donnees[titre_col].astype(str) == selection
                ]

                st.dataframe(
                    detail,
                    use_container_width=True,
                    hide_index=True
                )

                if score_col:

                    score = detail.iloc[0][score_col]

                    if pd.notna(score):
                        st.metric(
                            "Score moyen d'exposition OIT",
                            f"{score:.3f}"
                        )

        else:
            st.error(
                "La colonne du nom de profession est introuvable."
            )

    else:
        show_missing_file("base_professions_exposition.csv")


# ============================================================
# 11. MÉTHODOLOGIE
# ============================================================

elif page == "Méthodologie":

    st.markdown(
        "<div class='section-title'>Méthodologie de recherche</div>",
        unsafe_allow_html=True,
    )

    st.write(
        """
        Cette étude combine des données statistiques nationales
        sur l'emploi avec des informations internationales
        relatives aux tâches et aux professions.
        """
    )

    st.subheader("1. Objectif de l'étude")

    st.write(
        """
        L'objectif est d'étudier dans quelle mesure
        l'intelligence artificielle pourrait transformer
        les métiers et les compétences professionnelles
        au Sénégal.
        """
    )

    st.subheader("2. Sources et bases de données")

    st.markdown(
        """
        - Données nationales sur l'emploi au Sénégal.
        - Données sur le chômage et les jeunes NEET.
        - Référentiel professionnel O*NET.
        - Classification internationale ISCO-08.
        - Indicateurs d'exposition aux tâches et professions
          issus des travaux de l'OIT.
        """
    )

    st.subheader("3. Traitement des données")

    st.markdown(
        """
        Les principales étapes de traitement sont :

        1. Collecte et organisation des données.
        2. Nettoyage des fichiers et vérification des valeurs.
        3. Harmonisation des professions.
        4. Correspondance entre les codes O*NET et ISCO-08.
        5. Analyse des scores d'exposition.
        6. Construction des indicateurs et visualisations.
        """
    )

    st.subheader("4. Interprétation des résultats")

    st.markdown(
        """
        Les catégories d'exposition permettent d'étudier
        les différences entre les professions.

        Une exposition élevée ne signifie pas nécessairement
        qu'un métier va disparaître. L'IA peut automatiser
        certaines tâches, assister les travailleurs ou modifier
        les compétences nécessaires à l'exercice d'une profession.
        """
    )

    st.subheader("5. Limites de l'étude")

    st.markdown(
        """
        - Le référentiel O*NET décrit principalement les professions
          dans le contexte américain.
        - Les tâches exercées dans un même métier peuvent varier
          selon le contexte économique et social.
        - Les correspondances entre O*NET et ISCO-08 ne sont pas
          toujours univoques.
        - Les scores d'exposition ne mesurent pas directement
          les pertes d'emploi au Sénégal.
        - Les résultats doivent être interprétés comme des
          indications d'exposition potentielle, et non comme
          des prévisions certaines.
        """
    )

    st.markdown(
        """
        <div class="info-box">
            <strong>Précaution scientifique :</strong><br>
            Les résultats internationaux sont utilisés comme
            références analytiques. Ils ne constituent pas
            automatiquement une mesure directe de l'exposition
            réelle des travailleurs sénégalais.
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# 12. PIED DE PAGE
# ============================================================

st.markdown("---")

st.caption(
    "AFRICA-AI-EMPLOYMENT-SENEGAL | "
    "Tableau de bord de recherche statistique"
)