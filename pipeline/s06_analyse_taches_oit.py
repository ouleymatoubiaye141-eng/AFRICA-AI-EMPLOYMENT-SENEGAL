from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


# =====================================================
# 1. CONFIGURATION
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

FICHIER_SOURCE = (
    BASE_DIR / "data/reference/ilo/scores_genai_oit_2025.xlsx"
)

DOSSIER_RESULTATS = BASE_DIR / "resultats"
DOSSIER_FIGURES = BASE_DIR / "figures"

for dossier in [DOSSIER_RESULTATS, DOSSIER_FIGURES]:
    dossier.mkdir(parents=True, exist_ok=True)


# =====================================================
# 2. CHARGEMENT ET VALIDATION
# =====================================================

print("\n========================================")
print("ANALYSE DES TÂCHES - DONNÉES OIT 2025")
print("========================================")

df = pd.read_excel(FICHIER_SOURCE)

colonnes_requises = [
    "ISCO_08",
    "Title",
    "taskID",
    "Task_ISCO",
    "score_2025",
    "score_2023",
    "potential25",
    "mean_score_2025",
    "source"
]

manquantes = [
    col for col in colonnes_requises if col not in df.columns
]

if manquantes:
    raise ValueError(f"Colonnes manquantes : {manquantes}")

if df["score_2025"].isna().any():
    raise ValueError("Des scores individuels sont manquants.")

if df["potential25"].isna().any():
    raise ValueError("Des catégories potential25 sont manquantes.")

print(f"\nNombre de tâches : {len(df)}")
print(f"Nombre de professions : {df['ISCO_08'].nunique()}")


# =====================================================
# 3. CONSTRUCTION DE LA BASE DES PROFESSIONS
# =====================================================

controle = (
    df.groupby(["ISCO_08", "Title"])
    .agg(
        nombre_categories=("potential25", "nunique"),
        nombre_scores_publies=("mean_score_2025", "nunique")
    )
    .reset_index()
)

if (controle["nombre_categories"] > 1).any():
    raise ValueError(
        "Certaines professions possèdent plusieurs catégories "
        "potential25. Vérification nécessaire."
    )

professions = (
    df.groupby(["ISCO_08", "Title"])
    .agg(
        nombre_taches=("taskID", "count"),
        score_moyen_taches=("score_2025", "mean"),
        score_mediane_taches=("score_2025", "median"),
        score_min=("score_2025", "min"),
        score_max=("score_2025", "max"),
        score_publie_oit=("mean_score_2025", "first"),
        categorie_oit=("potential25", "first")
    )
    .reset_index()
)

professions["ecart_moyenne"] = (
    professions["score_moyen_taches"]
    - professions["score_publie_oit"]
)

print("\nCatégories constantes par profession : vérification réussie.")


# =====================================================
# 4. STATISTIQUES DESCRIPTIVES DES TÂCHES
# =====================================================

statistiques = df["score_2025"].describe().to_frame(
    name="score_2025"
)

statistiques.to_csv(
    DOSSIER_RESULTATS / "statistiques_taches_oit.csv"
)

print("\n===== STATISTIQUES DES SCORES DES TÂCHES =====")
print(statistiques.round(4))


# =====================================================
# 5. DISTRIBUTION DES CATÉGORIES PAR PROFESSION
# =====================================================

ordre_categories = [
    "Not Exposed",
    "Minimal Exposure",
    "Exposed: Gradient 1",
    "Exposed: Gradient 2",
    "Exposed: Gradient 3",
    "Exposed: Gradient 4"
]

distribution_professions = (
    professions["categorie_oit"]
    .value_counts()
    .reindex(ordre_categories, fill_value=0)
    .rename_axis("categorie")
    .reset_index(name="nombre_professions")
)

distribution_professions["pourcentage"] = (
    distribution_professions["nombre_professions"]
    / len(professions) * 100
)

distribution_professions.to_csv(
    DOSSIER_RESULTATS / "distribution_categories_professions_oit.csv",
    index=False
)

print("\n===== CATÉGORIES PAR PROFESSION =====")
print(distribution_professions.round(2).to_string(index=False))


# =====================================================
# 6. DISTRIBUTION DES TÂCHES SELON LA CATÉGORIE
#    DE LEUR PROFESSION
# =====================================================

distribution_taches = (
    df["potential25"]
    .value_counts()
    .reindex(ordre_categories, fill_value=0)
    .rename_axis("categorie_profession")
    .reset_index(name="nombre_taches")
)

distribution_taches["pourcentage"] = (
    distribution_taches["nombre_taches"] / len(df) * 100
)

distribution_taches.to_csv(
    DOSSIER_RESULTATS /
    "distribution_taches_selon_categorie_profession_oit.csv",
    index=False
)

print("\n===== TÂCHES SELON LA CATÉGORIE DE LEUR PROFESSION =====")
print(distribution_taches.round(2).to_string(index=False))


# =====================================================
# 7. CLASSEMENT DES TÂCHES PAR SCORE INDIVIDUEL
# =====================================================

top_taches = (
    df.sort_values("score_2025", ascending=False)
    [[
        "ISCO_08",
        "Title",
        "taskID",
        "Task_ISCO",
        "score_2025",
        "potential25",
        "source"
    ]]
    .head(20)
)

top_taches.to_csv(
    DOSSIER_RESULTATS / "top_20_taches_exposition_oit.csv",
    index=False
)

print("\n===== TOP 20 DES SCORES INDIVIDUELS DES TÂCHES =====")
print(
    top_taches[
        ["ISCO_08", "Title", "score_2025", "potential25"]
    ].to_string(index=False)
)


# =====================================================
# 8. ANALYSE PAR PROFESSION
# =====================================================

professions = professions.sort_values(
    "score_publie_oit",
    ascending=False
)

professions.to_csv(
    DOSSIER_RESULTATS / "analyse_professions_taches_oit.csv",
    index=False
)

print("\n===== TOP 20 DES PROFESSIONS =====")
print(
    professions[
        [
            "ISCO_08",
            "Title",
            "nombre_taches",
            "score_publie_oit",
            "score_moyen_taches",
            "categorie_oit"
        ]
    ].head(20).round(4).to_string(index=False)
)


# =====================================================
# 9. CONTRÔLE DES ÉCARTS ENTRE LES SCORES
# =====================================================

ecarts = professions.copy()

ecarts["ecart_absolu"] = ecarts["ecart_moyenne"].abs()

ecarts = ecarts.sort_values(
    "ecart_absolu",
    ascending=False
)

ecarts.to_csv(
    DOSSIER_RESULTATS / "controle_ecarts_scores_oit.csv",
    index=False
)

print("\n===== 10 PLUS GRANDS ÉCARTS =====")
print(
    ecarts[
        [
            "ISCO_08",
            "Title",
            "score_moyen_taches",
            "score_publie_oit",
            "ecart_moyenne"
        ]
    ].head(10).round(4).to_string(index=False)
)


# =====================================================
# 10. COMPARAISON DES SOURCES
# =====================================================

comparaison_sources = (
    df.groupby("source")
    .agg(
        nombre_taches=("score_2025", "count"),
        score_moyen_2023=("score_2023", "mean"),
        score_moyen_2025=("score_2025", "mean")
    )
    .reset_index()
)

comparaison_sources.to_csv(
    DOSSIER_RESULTATS / "comparaison_sources_oit.csv",
    index=False
)


# =====================================================
# 11. GRAPHIQUE DES CATÉGORIES PAR PROFESSION
# =====================================================

plt.figure(figsize=(11, 6))

plt.bar(
    distribution_professions["categorie"],
    distribution_professions["nombre_professions"]
)

plt.title("Distribution des professions selon leur catégorie d'exposition")
plt.xlabel("Catégorie d'exposition")
plt.ylabel("Nombre de professions")

plt.xticks(rotation=30, ha="right")
plt.tight_layout()

plt.savefig(
    DOSSIER_FIGURES / "distribution_categories_professions_oit.png",
    dpi=300
)

plt.close()


# =====================================================
# 12. GRAPHIQUE DES TÂCHES PAR CATÉGORIE
# =====================================================

plt.figure(figsize=(11, 6))

plt.bar(
    distribution_taches["categorie_profession"],
    distribution_taches["nombre_taches"]
)

plt.title(
    "Tâches recensées selon la catégorie d'exposition de leur profession"
)
plt.xlabel("Catégorie de la profession")
plt.ylabel("Nombre de tâches")

plt.xticks(rotation=30, ha="right")
plt.tight_layout()

plt.savefig(
    DOSSIER_FIGURES / "distribution_taches_selon_categorie_profession_oit.png",
    dpi=300
)

plt.close()


# =====================================================
# 13. GRAPHIQUE DES 15 PROFESSIONS
# =====================================================

top_professions = (
    professions.head(15)
    .sort_values("score_publie_oit")
)

plt.figure(figsize=(11, 7))

plt.barh(
    top_professions["Title"],
    top_professions["score_publie_oit"]
)

plt.title("15 professions aux scores moyens OIT les plus élevés")
plt.xlabel("Score moyen publié par l'OIT")
plt.ylabel("Professions")

plt.tight_layout()

plt.savefig(
    DOSSIER_FIGURES / "top_15_professions_oit.png",
    dpi=300
)

plt.close()


# =====================================================
# 14. HISTOGRAMME DES SCORES INDIVIDUELS
# =====================================================

plt.figure(figsize=(10, 6))

plt.hist(
    df["score_2025"],
    bins=20,
    edgecolor="black"
)

plt.title("Distribution des scores individuels d'exposition")
plt.xlabel("Score individuel d'exposition")
plt.ylabel("Nombre de tâches")

plt.tight_layout()

plt.savefig(
    DOSSIER_FIGURES / "histogramme_scores_taches_oit.png",
    dpi=300
)

plt.close()


# =====================================================
# 15. CORRELATION DES SCORES
# =====================================================

correlation = df[
    ["score_2025", "mean_score_2025"]
].corr()

correlation.to_csv(
    DOSSIER_RESULTATS / "correlation_scores_oit.csv"
)

print("\n===== CORRÉLATION DES SCORES =====")
print(correlation.round(4))


# =====================================================
# 16. BILAN FINAL
# =====================================================

print("\n========================================")
print("ANALYSE TERMINÉE AVEC SUCCÈS")
print("========================================")

print("\nFichiers CSV produits :")

for fichier in sorted(DOSSIER_RESULTATS.glob("*.csv")):
    print("CSV :", fichier.name)

print("\nGraphiques produits :")

for fichier in sorted(DOSSIER_FIGURES.glob("*.png")):
    print("GRAPHIQUE :", fichier.name)

print("\nNombre total de tâches :", len(df))
print("Nombre total de professions :", len(professions))

print("\nFin du programme.")
