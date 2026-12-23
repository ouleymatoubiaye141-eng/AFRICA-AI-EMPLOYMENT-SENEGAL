from pathlib import Path
import pandas as pd

# ==========================================================
# 1. CONFIGURATION
# ==========================================================

BASE = Path(__file__).resolve().parents[1]

DATA = BASE / "data"
INTER = DATA / "intermediaire"
ILO_FILE = DATA / "reference" / "ilo" / "scores_genai_oit_2025.xlsx"

print("\n==============================================")
print(" AFRICA AI & EMPLOYMENT INTELLIGENCE - SENEGAL")
print(" PREPARATION ET CONSOLIDATION DES DONNEES")
print("==============================================\n")


# ==========================================================
# 2. CHARGEMENT DES DONNEES
# ==========================================================

print("[1/6] Chargement des fichiers...")

taches = pd.read_csv(INTER / "base_evaluation_exposition.csv")

correspondances = pd.read_csv(
    INTER / "synthese_correspondances_onet_isco.csv"
)

audit = pd.read_csv(
    INTER / "audit_correspondances_onet_isco.csv"
)

oit = pd.read_excel(ILO_FILE)

print("Tâches O*NET :", len(taches))
print("Professions O*NET :", len(correspondances))
print("Lignes de correspondance :", len(audit))
print("Tâches ISCO dans les données OIT :", len(oit))


# ==========================================================
# 3. CONSTRUCTION DES CORRESPONDANCES
# ==========================================================

print("\n[2/6] Analyse des correspondances O*NET - ISCO...")

# Une liste de tous les codes ISCO possibles par profession O*NET.
candidats = (
    audit.dropna(subset=["isco08"])
    .assign(isco08=lambda x: x["isco08"].astype(int))
    .groupby("O*NET-SOC Code")["isco08"]
    .agg(lambda x: sorted(set(x)))
    .reset_index(name="codes_isco_possibles")
)

candidats["nb_codes_verifies"] = (
    candidats["codes_isco_possibles"].str.len()
)

professions = correspondances.merge(
    candidats,
    on="O*NET-SOC Code",
    how="left"
)

professions["codes_isco_possibles"] = (
    professions["codes_isco_possibles"].apply(
        lambda x: x if isinstance(x, list) else []
    )
)

professions["nb_codes_verifies"] = (
    professions["nb_codes_verifies"].fillna(0).astype(int)
)

# Contrôle entre la synthèse et l'audit détaillé.
if not (
    professions["nb_codes_isco"].fillna(0).astype(int)
    == professions["nb_codes_verifies"]
).all():
    raise ValueError(
        "Incohérence entre la synthèse et l'audit des correspondances."
    )

# Un code ISCO est attribué uniquement si la correspondance est unique.
professions["ISCO_08_unique"] = pd.NA

masque_unique = professions["nb_codes_verifies"] == 1

professions.loc[masque_unique, "ISCO_08_unique"] = (
    professions.loc[masque_unique, "codes_isco_possibles"]
    .apply(lambda x: x[0])
)

professions["ISCO_08_unique"] = professions[
    "ISCO_08_unique"
].astype("Int64")

print("Correspondances uniques :", masque_unique.sum())
print(
    "Correspondances multiples :",
    (professions["nb_codes_verifies"] > 1).sum()
)
print(
    "Sans correspondance :",
    (professions["nb_codes_verifies"] == 0).sum()
)


# ==========================================================
# 4. PREPARATION DES SCORES OIT
# ==========================================================

print("\n[3/6] Préparation des indicateurs OIT...")

colonnes_oit = [
    "ISCO_08",
    "mean_score_2025",
    "SD_2025",
    "potential25"
]

# Vérifier que les statistiques sont cohérentes
# entre les tâches d'une même profession.
controle = oit.groupby("ISCO_08").agg(
    nb_moyennes=("mean_score_2025", "nunique"),
    nb_ecarts_types=("SD_2025", "nunique"),
    nb_categories=("potential25", "nunique")
)

if (
    (controle > 1).any().any()
):
    raise ValueError(
        "Les indicateurs OIT ne sont pas constants par profession."
    )

# Une ligne par profession ISCO-08.
oit_professions = (
    oit[colonnes_oit]
    .drop_duplicates(subset=["ISCO_08"])
    .copy()
)

oit_professions["ISCO_08"] = (
    oit_professions["ISCO_08"].astype(int)
)

print("Professions ISCO dans les données OIT :", len(oit_professions))


# ==========================================================
# 5. FUSION DES DONNEES
# ==========================================================

print("\n[4/6] Fusion des professions et des scores OIT...")

professions = professions.merge(
    oit_professions,
    left_on="ISCO_08_unique",
    right_on="ISCO_08",
    how="left",
    validate="many_to_one"
)

professions = professions.rename(columns={
    "mean_score_2025": "exposition_moyenne_oit",
    "SD_2025": "ecart_type_oit",
    "potential25": "categorie_exposition_oit"
})

# Fusion des informations professionnelles dans le catalogue des tâches.
colonnes_professions = [
    "O*NET-SOC Code",
    "ISCO_08_unique",
    "codes_isco_possibles",
    "nb_codes_verifies",
    "statut_correspondance",
    "exposition_moyenne_oit",
    "ecart_type_oit",
    "categorie_exposition_oit"
]

base_finale = taches.merge(
    professions[colonnes_professions],
    on="O*NET-SOC Code",
    how="left",
    validate="many_to_one"
)

if len(base_finale) != len(taches):
    raise ValueError(
        "Le nombre de tâches a changé après la fusion."
    )


# ==========================================================
# 6. EXPORT ET CONTROLES
# ==========================================================

print("\n[5/6] Export des bases consolidées...")

fichier_professions = INTER / "base_professions_exposition.csv"
fichier_taches = INTER / "base_taches_exposition_consolidee.csv"

professions.to_csv(fichier_professions, index=False)
base_finale.to_csv(fichier_taches, index=False)

print("\n[6/6] Contrôles finaux...")

print("Nombre de professions :", len(professions))
print("Nombre de tâches :", len(base_finale))

print(
    "Professions avec score OIT :",
    professions["exposition_moyenne_oit"].notna().sum()
)

print(
    "Tâches avec correspondance ISCO unique :",
    base_finale["ISCO_08_unique"].notna().sum()
)

print("\n=== CATEGORIES DE CORRESPONDANCE ===")
print(professions["statut_correspondance"].value_counts().to_string())

print("\n=== CATEGORIES D'EXPOSITION OIT ===")
print(
    professions["categorie_exposition_oit"]
    .value_counts(dropna=False)
    .to_string()
)

print("\nFichiers créés :")
print(fichier_professions)
print(fichier_taches)

print("\nPREPARATION TERMINEE AVEC SUCCES.")
