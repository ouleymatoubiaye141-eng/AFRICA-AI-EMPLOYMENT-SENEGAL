from pathlib import Path
import pandas as pd

# 1. CONFIGURATION

DOSSIER = Path("data/reference/onet")
SORTIE = Path("data/intermediaire")

SORTIE.mkdir(parents=True, exist_ok=True)

# 2. CHARGEMENT DES DONNEES

print("\nCHARGEMENT DES DONNEES O*NET...")

professions = pd.read_csv(DOSSIER / "occupation_data.csv")
taches = pd.read_csv(DOSSIER / "task_statements.csv")
competences = pd.read_csv(DOSSIER / "transferable_skills.csv")

print("Professions :", len(professions))
print("Taches :", len(taches))
print("Competences :", len(competences))

# 3. CATALOGUE DES PROFESSIONS ET DES TACHES

print("\nCONSTRUCTION DU CATALOGUE DES TACHES...")

catalogue_taches = taches.merge(
    professions[["O*NET-SOC Code", "Description"]],
    on="O*NET-SOC Code",
    how="left"
)

catalogue_taches.to_csv(
    SORTIE / "catalogue_taches_professions.csv",
    index=False,
    encoding="utf-8-sig"
)

# 4. SYNTHESE DES TACHES PAR PROFESSION

print("\nANALYSE DES TACHES PAR PROFESSION...")

synthese_taches = (
    taches.groupby(["O*NET-SOC Code", "Title", "Task Type"])
    .size()
    .unstack(fill_value=0)
    .reset_index()
)

for colonne in ["Core", "Supplemental"]:
    if colonne not in synthese_taches.columns:
        synthese_taches[colonne] = 0

synthese_taches["Total tâches"] = (
    synthese_taches["Core"]
    + synthese_taches["Supplemental"]
)

synthese_taches.to_csv(
    SORTIE / "synthese_taches_professions.csv",
    index=False,
    encoding="utf-8-sig"
)

# 5. CATALOGUE DES COMPETENCES

print("\nANALYSE DES COMPETENCES...")

competences_selection = competences[
    [
        "O*NET-SOC Code",
        "Title",
        "Element ID",
        "Element Name",
        "Scale ID",
        "Scale Name",
        "Data Value",
        "N",
        "Standard Error",
        "Lower CI Bound",
        "Upper CI Bound",
        "Date",
        "Domain Source"
    ]
].copy()

competences_selection.to_csv(
    SORTIE / "catalogue_competences_professions.csv",
    index=False,
    encoding="utf-8-sig"
)

# 6. CONTROLES DE QUALITE

print("\nCONTROLES DE QUALITE...")

print(
    "Descriptions manquantes :",
    catalogue_taches["Description"].isna().sum()
)

print(
    "Codes de professions distincts :",
    catalogue_taches["O*NET-SOC Code"].nunique()
)

# 7. RESULTATS

print("\n" + "=" * 50)
print("ANALYSE S04 TERMINEE")
print("=" * 50)

print("\nFICHIERS GENERES :")
print("1. catalogue_taches_professions.csv")
print("2. synthese_taches_professions.csv")
print("3. catalogue_competences_professions.csv")

print("\nTOP 10 DES PROFESSIONS PAR NOMBRE DE TACHES :")

print(
    synthese_taches
    .sort_values("Total tâches", ascending=False)
    .head(10)[
        ["Title", "Core", "Supplemental", "Total tâches"]
    ].to_string(index=False)
)

print("\nResultats enregistres dans :", SORTIE)
