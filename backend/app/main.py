from pathlib import Path
import os

import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware


# =========================================================
# CONFIGURATION DES CHEMINS
# =========================================================

ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = ROOT / "data" / "intermediaire"

TRANSLATIONS_FILE = ROOT / "professions_bilingues_traduction_initiale.csv"


# =========================================================
# INITIALISATION DE L'API
# =========================================================

app = FastAPI(
    title="AFRICA AI EMPLOYMENT API",
    description=(
        "API d'analyse de l'emploi et de l'exposition "
        "des métiers à l'intelligence artificielle au Sénégal."
    ),
    version="1.0.0"
)


# =========================================================
# CONFIGURATION CORS
# =========================================================

FRONTEND_URL = os.getenv("FRONTEND_URL", "").strip().rstrip("/")

ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

if FRONTEND_URL:
    ALLOWED_ORIGINS.append(FRONTEND_URL)

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =========================================================
# FONCTIONS UTILITAIRES
# =========================================================

def load_csv(filename: str) -> pd.DataFrame:
    """
    Charge un fichier CSV depuis le dossier intermédiaire.
    """

    file_path = DATA_DIR / filename

    if not file_path.exists():
        raise HTTPException(
            status_code=404,
            detail=f"Fichier introuvable : {filename}"
        )

    try:
        return pd.read_csv(file_path, low_memory=False)

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Erreur de lecture : {str(error)}"
        )


def dataframe_to_records(df: pd.DataFrame):
    """
    Convertit un DataFrame en liste de dictionnaires JSON.
    Remplace les valeurs NaN par None.
    """

    clean = df.astype(object).where(pd.notna(df), None)

    return clean.to_dict(orient="records")


# =========================================================
# ROUTE PRINCIPALE
# =========================================================

@app.get("/")
def home():
    return {
        "message": "Bienvenue sur AFRICA AI EMPLOYMENT API",
        "status": "online",
        "version": "1.0.0"
    }


# =========================================================
# VÉRIFICATION DE L'API
# =========================================================

@app.get("/api/health")
def health():
    return {
        "status": "healthy"
    }


# =========================================================
# INDICATEURS NATIONAUX
# =========================================================

@app.get("/api/indicateurs")
def get_indicateurs():

    df = load_csv("indicateurs_nationaux.csv")

    return dataframe_to_records(df)


# =========================================================
# TAUX D'EMPLOI
# =========================================================

@app.get("/api/emploi")
def get_emploi():

    df = load_csv("taux_emploi_groupes.csv")

    return dataframe_to_records(df)


# =========================================================
# TAUX DE CHÔMAGE
# =========================================================

@app.get("/api/chomage")
def get_chomage():

    df = load_csv("taux_chomage_groupes.csv")

    return dataframe_to_records(df)


# =========================================================
# INDICATEURS NEET
# =========================================================

@app.get("/api/neet")
def get_neet():

    df = load_csv("taux_neet_groupes.csv")

    return dataframe_to_records(df)


# =========================================================
# EXPOSITION À L'IA
# =========================================================

@app.get("/api/exposition")
def get_exposition():

    df = load_csv("repartition_exposition_oit.csv")

    return dataframe_to_records(df)


# =========================================================
# TOP 10 DES PROFESSIONS EXPOSÉES
# =========================================================

@app.get("/api/top-professions")
def get_top_professions():

    df = load_csv("top_10_professions_exposition_oit.csv")

    return dataframe_to_records(df)


# =========================================================
# EXPLORATEUR DES PROFESSIONS
# =========================================================

@app.get("/api/professions")
def get_professions(
    search: str | None = None,
    categorie: str | None = None,
    score_min: float = 0,
    score_max: float = 1
):

    df = load_csv("base_professions_exposition.csv")

    # Recherche par nom de profession
    if search:
        df = df[
            df["Title"].astype(str).str.contains(
                search,
                case=False,
                na=False
            )
        ]

    # Filtrage par catégorie
    if categorie and "categorie_exposition_oit" in df.columns:

        df = df[
            df["categorie_exposition_oit"].astype(str) == categorie
        ]

    # Filtrage par score OIT
    score_col = "exposition_moyenne_oit"

    if score_col in df.columns:

        df[score_col] = pd.to_numeric(
            df[score_col],
            errors="coerce"
        )

        df = df[
            df[score_col].between(score_min, score_max)
        ]

    return {
        "total": len(df),
        "data": dataframe_to_records(df)
    }


# =========================================================
# TRADUCTIONS DES PROFESSIONS
# =========================================================

@app.get("/api/professions-traductions")
def get_professions_traductions():

    if not TRANSLATIONS_FILE.exists():

        raise HTTPException(
            status_code=404,
            detail="Fichier de traduction introuvable."
        )

    try:

        df = pd.read_csv(
            TRANSLATIONS_FILE,
            low_memory=False
        )

        return dataframe_to_records(df)

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Erreur de lecture des traductions : {str(error)}"
        )