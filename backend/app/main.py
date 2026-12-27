from pathlib import Path
import os
from typing import Optional

import pandas as pd
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field


ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "intermediaire"
COMPETENCES_FILE = ROOT / "data" / "reference" / "onet" / "transferable_skills.csv"
TRANSLATIONS_FILE = ROOT / "professions_bilingues_traduction_initiale.csv"


app = FastAPI(
    title="AFRICA AI EMPLOYMENT API",
    description="API d'analyse de l'emploi, des compétences et de l'exposition à l'IA au Sénégal.",
    version="2.0.0",
)

frontend_url = os.getenv("FRONTEND_URL", "").strip().rstrip("/")
allowed_origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]
if frontend_url:
    allowed_origins.extend(
        origin.strip().rstrip("/") for origin in frontend_url.split(",") if origin.strip()
    )

app.add_middleware(
    CORSMiddleware,
    allow_origins=list(dict.fromkeys(allowed_origins)),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def load_csv(filename: str) -> pd.DataFrame:
    file_path = DATA_DIR / filename
    if not file_path.exists():
        raise HTTPException(status_code=404, detail=f"Fichier introuvable : {filename}")
    try:
        return pd.read_csv(file_path, low_memory=False)
    except Exception as error:
        raise HTTPException(status_code=500, detail=f"Erreur de lecture : {error}") from error


def dataframe_to_records(df: pd.DataFrame):
    return df.astype(object).where(pd.notna(df), None).to_dict(orient="records")


def load_competences() -> pd.DataFrame:
    if not COMPETENCES_FILE.exists():
        raise HTTPException(status_code=404, detail="Fichier des compétences O*NET introuvable.")
    try:
        return pd.read_csv(COMPETENCES_FILE, low_memory=False)
    except Exception as error:
        raise HTTPException(status_code=500, detail=f"Erreur de lecture des compétences : {error}") from error


@app.get("/")
def home():
    return {"message": "Bienvenue sur AFRICA AI EMPLOYMENT API", "status": "online", "version": "2.0.0"}


@app.get("/api/health")
def health():
    return {"status": "healthy"}


@app.get("/api/indicateurs")
def get_indicateurs():
    return dataframe_to_records(load_csv("indicateurs_nationaux.csv"))


@app.get("/api/emploi")
def get_emploi():
    return dataframe_to_records(load_csv("taux_emploi_groupes.csv"))


@app.get("/api/chomage")
def get_chomage():
    return dataframe_to_records(load_csv("taux_chomage_groupes.csv"))


@app.get("/api/neet")
def get_neet():
    return dataframe_to_records(load_csv("taux_neet_groupes.csv"))


@app.get("/api/exposition")
def get_exposition():
    return dataframe_to_records(load_csv("repartition_exposition_oit.csv"))


@app.get("/api/top-professions")
def get_top_professions():
    return dataframe_to_records(load_csv("top_10_professions_exposition_oit.csv"))


@app.get("/api/professions")
def get_professions(
    search: Optional[str] = None,
    categorie: Optional[str] = None,
    score_min: float = 0,
    score_max: float = 1,
):
    df = load_csv("base_professions_exposition.csv")
    if search:
        df = df[df["Title"].astype(str).str.contains(search, case=False, na=False)]
    if categorie and "categorie_exposition_oit" in df.columns:
        df = df[df["categorie_exposition_oit"].astype(str) == categorie]
    score_col = "exposition_moyenne_oit"
    if score_col in df.columns:
        df[score_col] = pd.to_numeric(df[score_col], errors="coerce")
        df = df[df[score_col].between(score_min, score_max)]
    return {"total": len(df), "data": dataframe_to_records(df)}


@app.get("/api/professions-traductions")
def get_professions_traductions():
    if not TRANSLATIONS_FILE.exists():
        raise HTTPException(status_code=404, detail="Fichier de traduction introuvable.")
    try:
        return dataframe_to_records(pd.read_csv(TRANSLATIONS_FILE, low_memory=False))
    except Exception as error:
        raise HTTPException(status_code=500, detail=f"Erreur de lecture des traductions : {error}") from error


@app.get("/api/competences/metiers")
def get_metiers_competences():
    df = load_competences()
    metiers = sorted(df["Title"].dropna().astype(str).unique().tolist())
    return {"total": len(metiers), "source": "O*NET", "data": metiers}


@app.get("/api/competences")
def get_competences(metier: str):
    df = load_competences()
    df = df[df["Title"].astype(str).str.casefold() == metier.strip().casefold()].copy()
    if df.empty:
        raise HTTPException(status_code=404, detail="Métier introuvable dans la base O*NET.")
    df["Data Value"] = pd.to_numeric(df["Data Value"], errors="coerce")
    result = df.pivot_table(index="Element Name", columns="Scale Name", values="Data Value", aggfunc="first").reset_index()
    result = result.rename(columns={"Element Name": "competence", "Importance": "importance", "Level": "niveau"})
    return {"metier": metier, "total": len(result), "source": "O*NET", "reference": "Référence internationale, pas une mesure directe du marché sénégalais", "data": dataframe_to_records(result)}


class DiagnosticProfile(BaseModel):
    niveau_etudes: str = Field(min_length=2, max_length=100)
    filiere: str = Field(min_length=2, max_length=100)
    competences: list[str] = Field(default_factory=list)
    experiences: str = Field(default="", max_length=1000)
    centres_interet: list[str] = Field(default_factory=list)
    objectif: str = Field(default="", max_length=1000)


@app.post("/api/diagnostic")
def diagnostic(profile: DiagnosticProfile):
    base = load_csv("base_professions_exposition.csv")
    haystack = " ".join([
        profile.filiere,
        profile.objectif,
        " ".join(profile.competences),
        " ".join(profile.centres_interet),
        profile.experiences,
    ]).casefold()

    scored = []
    for record in dataframe_to_records(base):
        title = str(record.get("Title") or "")
        text = title.casefold()
        score = 0
        reasons = []
        for term in set(profile.competences + profile.centres_interet):
            term = term.strip().casefold()
            if term and term in text:
                score += 3
                reasons.append(f"Correspondance avec « {term} »")
        for term in profile.filiere.split():
            term = term.strip().casefold()
            if len(term) >= 4 and term in text:
                score += 2
                reasons.append("Correspondance avec la filière")
        if profile.objectif and any(word in text for word in profile.objectif.casefold().split() if len(word) >= 5):
            score += 2
            reasons.append("Correspondance avec l'objectif professionnel")
        if record.get("categorie_exposition_oit"):
            reasons.append("Profil de tâches associé à une exposition IA de référence OIT")
        scored.append({**record, "score": score, "raisons": list(dict.fromkeys(reasons)) or ["Profil de départ à affiner avec les compétences disponibles"]})

    scored.sort(key=lambda item: (item["score"], str(item.get("exposition_moyenne_oit") or "")), reverse=True)
    recommendations = scored[:10]
    return {
        "profil": profile.model_dump(),
        "total": len(recommendations),
        "source": "Calcul local à partir du référentiel O*NET/OIT disponible",
        "avertissement": "Les recommandations sont un point de départ, pas une prédiction d'embauche au Sénégal.",
        "data": recommendations,
    }


@app.get("/api/apprentissage")
def get_learning_plan(metier: str = Query(..., min_length=2), duree: int = Query(30, ge=30, le=90)):
    df = load_competences()
    occupation = df[df["Title"].astype(str).str.casefold() == metier.strip().casefold()].copy()
    if occupation.empty:
        raise HTTPException(status_code=404, detail="Métier introuvable dans O*NET.")
    occupation["Data Value"] = pd.to_numeric(occupation["Data Value"], errors="coerce")
    pivot = occupation.pivot_table(index="Element Name", columns="Scale Name", values="Data Value", aggfunc="max").reset_index()
    pivot = pivot.rename(columns={"Element Name": "competence", "Importance": "importance", "Level": "niveau"})
    ranked = pivot.sort_values(["importance", "niveau"], ascending=False, na_position="last").head(8)

    weeks = 4 if duree <= 30 else (8 if duree <= 60 else 12)
    plan = []
    for index, row in ranked.reset_index(drop=True).iterrows():
        week = min(index // 2 + 1, weeks)
        plan.append({
            "semaine": week,
            "competence": row["competence"],
            "importance": None if pd.isna(row.get("importance")) else round(float(row["importance"]), 2),
            "niveau_reference": None if pd.isna(row.get("niveau")) else round(float(row["niveau"]), 2),
            "objectif": f"Atteindre une maîtrise pratique de niveau intermédiaire en « {row['competence']} »",
            "verification": "Exercice pratique, mini-projet ou démonstration vérifiable",
        })
    return {
        "metier": metier,
        "duree_jours": duree,
        "source": "O*NET – compétences internationales",
        "data": plan,
        "ressources_generiques": [
            {"nom": "ANSD", "url": "https://www.ansd.sn/", "type": "Source officielle"},
            {"nom": "OIT Skills and Lifelong Learning", "url": "https://www.ilo.org/skills/", "type": "Formation et compétences"},
        ],
    }


@app.get("/api/opportunites")
def get_opportunities():
    return {
        "status": "aucune_annonce_vérifiée",
        "data": [],
        "message": "Aucune opportunité vérifiée n'est actuellement référencée. Les annonces ne sont pas inventées.",
        "sources_verifiables": [
            {"nom": "UN Jobs – Sénégal", "url": "https://senegal.un.org/fr/jobs", "type": "Emplois"},
            {"nom": "Un Talent – ONU", "url": "https://untalent.org/jobs", "type": "Emplois"},
            {"nom": "ANPEJ", "url": "https://www.anpej.sn/", "type": "Emplois et stages"},
            {"nom": "ADEPME", "url": "https://www.adepme.sn/", "type": "Programmes entrepreneurs"},
        ],
    }


@app.get("/api/simulateur")
def get_future_analysis(metier: str):
    professions = load_csv("base_professions_exposition.csv")
    row = professions[professions["Title"].astype(str).str.casefold() == metier.strip().casefold()]
    if row.empty:
        raise HTTPException(status_code=404, detail="Métier introuvable dans le référentiel d'exposition.")
    record = dataframe_to_records(row)[0]
    return {
        "metier": metier,
        "exposition": record,
        "interpretation": "Le score décrit une exposition potentielle des tâches à l'IA. Il ne constitue ni une probabilité de perte d'emploi ni une prévision certaine.",
        "strategies": [
            "Automatiser les tâches répétitives sous supervision humaine.",
            "Développer les compétences numériques, critiques et relationnelles.",
            "Suivre les tâches réellement affectées dans son organisation.",
        ],
        "source": "OIT – analyse de référence internationale",
    }
