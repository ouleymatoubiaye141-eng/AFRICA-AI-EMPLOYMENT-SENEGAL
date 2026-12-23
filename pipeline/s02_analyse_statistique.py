"""
AFRICA AI & EMPLOYMENT INTELLIGENCE - SENEGAL
Script 02 : Analyse statistique du marché de l'emploi

Source : Rapport ENES T2 2026 - ANSD
Objectif : Structurer les indicateurs et produire des tableaux statistiques.
"""

from pathlib import Path
import pandas as pd


# ==========================================================
# 1. CONFIGURATION
# ==========================================================

RACINE_PROJET = Path(__file__).resolve().parents[1]
DOSSIER_RESULTATS = RACINE_PROJET / "resultats"
DOSSIER_INTERMEDIAIRE = RACINE_PROJET / "data/intermediaire"
FICHIER_SOURCE = RACINE_PROJET / "data/brut/ENES_T2_2026_ANSD.pdf"

if not FICHIER_SOURCE.is_file():
    raise FileNotFoundError(f"Rapport source introuvable : {FICHIER_SOURCE}")

DOSSIER_RESULTATS.mkdir(parents=True, exist_ok=True)
DOSSIER_INTERMEDIAIRE.mkdir(parents=True, exist_ok=True)

SOURCE = "ANSD - Rapport ENES T2 2026"
PERIODE = "Deuxième trimestre 2026"


# ==========================================================
# 2. INDICATEURS NATIONAUX
# ==========================================================

indicateurs_nationaux = [
    {
        "indicateur": "Population en âge de travailler",
        "valeur": 12120496,
        "unite": "personnes",
        "population_reference": "Population âgée de 15 ans et plus",
        "definition": "Population âgée de 15 ans et plus"
    },
    {
        "indicateur": "Population active",
        "valeur": 6779717,
        "unite": "personnes",
        "population_reference": "Population âgée de 15 ans et plus",
        "definition": "Population active"
    },
    {
        "indicateur": "Taux d'activité",
        "valeur": 55.9,
        "unite": "%",
        "population_reference": "Population âgée de 15 ans et plus",
        "definition": "Part de la population active dans la population en âge de travailler"
    },
    {
        "indicateur": "Taux d'emploi",
        "valeur": 41.4,
        "unite": "%",
        "population_reference": "Population âgée de 15 ans et plus",
        "definition": "Taux d'emploi selon le rapport ANSD ; aides familiaux exclus"
    },
    {
        "indicateur": "Part de l'emploi salarié",
        "valeur": 41.0,
        "unite": "%",
        "population_reference": "Ensemble des emplois",
        "definition": "Part de l'emploi salarié dans l'ensemble des emplois"
    },
    {
        "indicateur": "Taux de chômage élargi",
        "valeur": 19.1,
        "unite": "%",
        "population_reference": "Population active au sens élargi",
        "definition": "Chômage selon la définition élargie utilisée par l'ANSD"
    },
    {
        "indicateur": "Taux de chômage BIT",
        "valeur": 3.2,
        "unite": "%",
        "population_reference": "Population active au sens strict du BIT",
        "definition": "Chômage selon les critères stricts du BIT"
    },
    {
        "indicateur": "Taux de NEET",
        "valeur": 35.3,
        "unite": "%",
        "population_reference": "Jeunes âgés de 15 à 24 ans",
        "definition": "Jeunes sans emploi et ne suivant ni études ni formation"
    }
]


# ==========================================================
# 3. TAUX D'EMPLOI PAR GROUPE
# ==========================================================

taux_emploi = [
    {"dimension": "National", "modalite": "Ensemble", "valeur": 41.4},
    {"dimension": "Milieu de résidence", "modalite": "Urbain", "valeur": 46.9},
    {"dimension": "Milieu de résidence", "modalite": "Rural", "valeur": 33.2},
    {"dimension": "Age", "modalite": "Jeunes (15-34 ans)", "valeur": 30.6},
    {"dimension": "Age", "modalite": "Adultes (35 ans et plus)", "valeur": 57.7}
]


# ==========================================================
# 4. TAUX DE CHOMAGE ELARGI PAR GROUPE
# ==========================================================

taux_chomage = [
    {"dimension": "National", "modalite": "Ensemble", "valeur": 19.1},
    {"dimension": "Milieu de résidence", "modalite": "Urbain", "valeur": 12.6},
    {"dimension": "Milieu de résidence", "modalite": "Rural", "valeur": 29.2},
    {"dimension": "Age", "modalite": "Jeunes (15-34 ans)", "valeur": 23.5},
    {"dimension": "Age", "modalite": "Adultes (35 ans et plus)", "valeur": 14.7}
]


# ==========================================================
# 5. TAUX DE NEET PAR GROUPE
# ==========================================================

taux_neet = [
    {"dimension": "National", "modalite": "Ensemble", "valeur": 35.3},
    {"dimension": "Milieu de résidence", "modalite": "Urbain", "valeur": 27.5},
    {"dimension": "Milieu de résidence", "modalite": "Rural", "valeur": 46.3},
    {"dimension": "Sexe", "modalite": "Hommes", "valeur": 29.4},
    {"dimension": "Sexe", "modalite": "Femmes", "valeur": 40.4}
]


# ==========================================================
# 6. CREATION DES DATAFRAMES
# ==========================================================

df_national = pd.DataFrame(indicateurs_nationaux)
df_emploi = pd.DataFrame(taux_emploi)
df_chomage = pd.DataFrame(taux_chomage)
df_neet = pd.DataFrame(taux_neet)

for df, page_pdf in [
    (df_national, 3),
    (df_emploi, 5),
    (df_chomage, 8),
    (df_neet, 8),
]:
    df["periode"] = PERIODE
    df["source"] = SOURCE
    df["document_source"] = FICHIER_SOURCE.relative_to(RACINE_PROJET).as_posix()
    df["reference_page_pdf"] = page_pdf


# ==========================================================
# 7. AFFICHAGE DES INDICATEURS
# ==========================================================

print("\n" + "=" * 60)
print("ANALYSE STATISTIQUE DU MARCHE DE L'EMPLOI AU SENEGAL")
print("=" * 60)

print("\n1. INDICATEURS NATIONAUX")
print(df_national.to_string(index=False))

print("\n2. TAUX D'EMPLOI PAR GROUPE")
print(df_emploi.to_string(index=False))

print("\n3. TAUX DE CHOMAGE ELARGI PAR GROUPE")
print(df_chomage.to_string(index=False))

print("\n4. TAUX DE NEET PAR GROUPE")
print(df_neet.to_string(index=False))


# ==========================================================
# 8. COMPARAISONS STATISTIQUES
# ==========================================================

print("\n5. COMPARAISONS STATISTIQUES")

ecart_emploi_urbain_rural = 46.9 - 33.2
ecart_emploi_adultes_jeunes = 57.7 - 30.6
ecart_chomage_rural_urbain = 29.2 - 12.6
ecart_neet_femmes_hommes = 40.4 - 29.4

print(
    f"Écart du taux d'emploi urbain/rural : "
    f"{ecart_emploi_urbain_rural:.1f} points"
)

print(
    f"Écart du taux d'emploi adultes/jeunes : "
    f"{ecart_emploi_adultes_jeunes:.1f} points"
)

print(
    f"Écart du chômage rural/urbain : "
    f"{ecart_chomage_rural_urbain:.1f} points"
)

print(
    f"Écart du taux de NEET femmes/hommes : "
    f"{ecart_neet_femmes_hommes:.1f} points"
)


# ==========================================================
# 9. EXPORTATION DES RESULTATS
# ==========================================================

df_national.to_csv(
    DOSSIER_INTERMEDIAIRE / "indicateurs_nationaux.csv",
    index=False,
    encoding="utf-8-sig"
)

df_emploi.to_csv(
    DOSSIER_INTERMEDIAIRE / "taux_emploi_groupes.csv",
    index=False,
    encoding="utf-8-sig"
)

df_chomage.to_csv(
    DOSSIER_INTERMEDIAIRE / "taux_chomage_groupes.csv",
    index=False,
    encoding="utf-8-sig"
)

df_neet.to_csv(
    DOSSIER_INTERMEDIAIRE / "taux_neet_groupes.csv",
    index=False,
    encoding="utf-8-sig"
)


# ==========================================================
# 10. BILAN FINAL
# ==========================================================

print("\n" + "=" * 60)
print("ANALYSE TERMINEE AVEC SUCCES !")
print("=" * 60)

print("\nFichiers CSV générés :")

print("- indicateurs_nationaux.csv")
print("- taux_emploi_groupes.csv")
print("- taux_chomage_groupes.csv")
print("- taux_neet_groupes.csv")

print(f"\nDossier de sortie : {DOSSIER_INTERMEDIAIRE}")