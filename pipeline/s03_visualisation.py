"""
AFRICA AI & EMPLOYMENT INTELLIGENCE - SENEGAL
Script 03 : Visualisation statistique du marché de l'emploi

Source : ANSD - Rapport ENES T2 2026
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ==========================================================
# 1. CONFIGURATION
# ==========================================================

RACINE_PROJET = Path(__file__).resolve().parents[1]
DOSSIER_DONNEES = RACINE_PROJET / "data/intermediaire"
DOSSIER_FIGURES = RACINE_PROJET / "figures"

DOSSIER_FIGURES.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid", palette="viridis")

print("\n" + "=" * 60)
print("VISUALISATION STATISTIQUE DU MARCHE DE L'EMPLOI")
print("=" * 60)


def charger_csv(nom_fichier, colonnes_requises):
    """Charge un CSV du projet et vérifie son schéma minimal."""
    chemin = DOSSIER_DONNEES / nom_fichier
    if not chemin.is_file():
        raise FileNotFoundError(f"Fichier de données introuvable : {chemin}")

    donnees = pd.read_csv(chemin, encoding="utf-8-sig")
    colonnes_manquantes = set(colonnes_requises) - set(donnees.columns)
    if colonnes_manquantes:
        raise ValueError(
            f"Colonnes manquantes dans {chemin.name} : "
            f"{', '.join(sorted(colonnes_manquantes))}"
        )
    return donnees


# ==========================================================
# 2. CHARGEMENT DES DONNEES
# ==========================================================

colonnes_groupes = ["dimension", "modalite", "valeur"]
df_emploi = charger_csv("taux_emploi_groupes.csv", colonnes_groupes)
df_chomage = charger_csv("taux_chomage_groupes.csv", colonnes_groupes)
df_neet = charger_csv("taux_neet_groupes.csv", colonnes_groupes)

print("\nDonnées chargées avec succès.")


# ==========================================================
# 3. GRAPHIQUE DU TAUX D'EMPLOI
# ==========================================================

plt.figure(figsize=(10, 6))

sns.barplot(
    data=df_emploi,
    x="modalite",
    y="valeur",
    hue="modalite",
    legend=False
)

plt.title(
    "Taux d'emploi au Sénégal selon les groupes - ENES T2 2026",
    fontsize=14,
    fontweight="bold"
)

plt.xlabel("Groupes de population")
plt.ylabel("Taux d'emploi (%)")
plt.xticks(rotation=20)
plt.ylim(0, 70)

plt.tight_layout()

plt.savefig(
    DOSSIER_FIGURES / "01_taux_emploi.png",
    dpi=300
)

plt.close()

print("Graphique 1 : taux d'emploi enregistré.")


# ==========================================================
# 4. GRAPHIQUE DU TAUX DE CHOMAGE
# ==========================================================

plt.figure(figsize=(10, 6))

sns.barplot(
    data=df_chomage,
    x="modalite",
    y="valeur",
    hue="modalite",
    legend=False
)

plt.title(
    "Taux de chômage élargi au Sénégal - ENES T2 2026",
    fontsize=14,
    fontweight="bold"
)

plt.xlabel("Groupes de population")
plt.ylabel("Taux de chômage (%)")
plt.xticks(rotation=20)
plt.ylim(0, 35)

plt.tight_layout()

plt.savefig(
    DOSSIER_FIGURES / "02_taux_chomage.png",
    dpi=300
)

plt.close()

print("Graphique 2 : taux de chômage enregistré.")


# ==========================================================
# 5. GRAPHIQUE DU TAUX DE NEET
# ==========================================================

plt.figure(figsize=(10, 6))

sns.barplot(
    data=df_neet,
    x="modalite",
    y="valeur",
    hue="modalite",
    legend=False
)

plt.title(
    "Taux de NEET au Sénégal - ENES T2 2026",
    fontsize=14,
    fontweight="bold"
)

plt.xlabel("Groupes de population")
plt.ylabel("Taux de NEET (%)")
plt.xticks(rotation=20)
plt.ylim(0, 55)

plt.tight_layout()

plt.savefig(
    DOSSIER_FIGURES / "03_taux_neet.png",
    dpi=300
)

plt.close()

print("Graphique 3 : taux de NEET enregistré.")


# ==========================================================
# 6. GRAPHIQUE COMPARATIF EMPLOI / CHOMAGE
# ==========================================================

dimensions_comparables = ["Milieu de résidence", "Age"]
emploi_comparaison = (
    df_emploi.loc[
        df_emploi["dimension"].isin(dimensions_comparables),
        ["dimension", "modalite", "valeur"],
    ]
    .rename(columns={"valeur": "Taux d'emploi"})
)
chomage_comparaison = (
    df_chomage.loc[
        df_chomage["dimension"].isin(dimensions_comparables),
        ["dimension", "modalite", "valeur"],
    ]
    .rename(columns={"valeur": "Taux de chômage élargi"})
)
comparaison = emploi_comparaison.merge(
    chomage_comparaison,
    on=["dimension", "modalite"],
    how="inner",
    validate="one_to_one",
)
if comparaison.empty:
    raise ValueError("Aucun groupe commun pour comparer emploi et chômage.")
comparaison["Groupe"] = comparaison["modalite"]

comparaison_longue = comparaison.melt(
    id_vars="Groupe",
    value_vars=["Taux d'emploi", "Taux de chômage élargi"],
    var_name="Indicateur",
    value_name="Taux"
)

plt.figure(figsize=(11, 6))

sns.barplot(
    data=comparaison_longue,
    x="Groupe",
    y="Taux",
    hue="Indicateur"
)

plt.title(
    "Comparaison emploi et chômage selon les groupes",
    fontsize=14,
    fontweight="bold"
)

plt.xlabel("Groupes de population")
plt.ylabel("Taux (%)")

plt.tight_layout()

plt.savefig(
    DOSSIER_FIGURES / "04_comparaison_emploi_chomage.png",
    dpi=300
)

plt.close()

print("Graphique 4 : comparaison enregistrée.")


# ==========================================================
# 7. SYNTHESE DES GRAPHIQUES
# ==========================================================

print("\n" + "=" * 60)
print("VISUALISATIONS TERMINEES AVEC SUCCES")
print("=" * 60)

print("\nFichiers générés :")

for fichier in sorted(DOSSIER_FIGURES.glob("*.png")):
    print(f"- {fichier}")

print("\nDossier de sortie :", DOSSIER_FIGURES)