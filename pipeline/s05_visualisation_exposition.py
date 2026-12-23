from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parents[1]
INTER = BASE / "data" / "intermediaire"
FIGURES = BASE / "figures"
FIGURES.mkdir(exist_ok=True)

df = pd.read_csv(INTER / "base_professions_exposition.csv")

df = df[
    (df["statut_correspondance"] == "Correspondance unique")
    & df["categorie_exposition_oit"].notna()
].copy()

# Graphique 1 : répartition des catégories
ordre = [
    "Not Exposed",
    "Minimal Exposure",
    "Exposed: Gradient 1",
    "Exposed: Gradient 2",
    "Exposed: Gradient 3",
    "Exposed: Gradient 4",
]

repartition = (
    df["categorie_exposition_oit"]
    .value_counts()
    .reindex(ordre, fill_value=0)
)

plt.figure(figsize=(11, 6))
ax = repartition.sort_values().plot(kind="barh")
ax.set_title("Répartition des professions par catégorie d'exposition à l'IA")
ax.set_xlabel("Nombre de professions O*NET")
ax.set_ylabel("Catégorie OIT")
ax.grid(axis="x", alpha=0.25)

for i, valeur in enumerate(repartition.sort_values()):
    ax.text(valeur + 2, i, str(valeur), va="center")

plt.tight_layout()
plt.savefig(FIGURES / "05_repartition_exposition_oit.png", dpi=200)
plt.close()

# Graphique 2 : scores par code ISCO unique
isco = (
    df.groupby("ISCO_08_unique", as_index=False)
    .agg(
        score=("exposition_moyenne_oit", "first"),
        categorie=("categorie_exposition_oit", "first"),
        nombre_professions_onet=("O*NET-SOC Code", "nunique")
    )
)

top = isco.sort_values("score", ascending=False).head(15)
top = top.sort_values("score")

plt.figure(figsize=(11, 7))
ax = plt.barh(
    top["ISCO_08_unique"].astype(int).astype(str),
    top["score"]
)
plt.title("15 codes ISCO avec les scores moyens d'exposition les plus élevés")
plt.xlabel("Score moyen d'exposition OIT")
plt.ylabel("Code ISCO-08")
plt.xlim(0, 1)
plt.grid(axis="x", alpha=0.25)
plt.tight_layout()
plt.savefig(FIGURES / "06_top_codes_isco_exposition.png", dpi=200)
plt.close()

print("Graphiques créés :")
print(FIGURES / "05_repartition_exposition_oit.png")
print(FIGURES / "06_top_codes_isco_exposition.png")
print("Professions analysées :", len(df))
print("Codes ISCO distincts :", isco["ISCO_08_unique"].nunique())
