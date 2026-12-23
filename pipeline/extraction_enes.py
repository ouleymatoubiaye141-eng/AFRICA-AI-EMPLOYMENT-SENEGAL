from pathlib import Path
import pymupdf

RACINE_PROJET = Path(__file__).resolve().parents[1]
PDF_PATH = RACINE_PROJET / "data/brut/ENES_T2_2026_ANSD.pdf"
OUTPUT_PATH = RACINE_PROJET / "data/intermediaire/ENES_T2_2026_texte.txt"


def extraire_texte():
    if not PDF_PATH.is_file():
        raise FileNotFoundError(f"Rapport source introuvable : {PDF_PATH}")

    document = pymupdf.open(PDF_PATH)
    textes = []

    print(f"Nombre de pages : {document.page_count}")

    try:
        for numero, page in enumerate(document, start=1):
            texte = page.get_text()
            textes.append(f"\n--- PAGE {numero} ---\n{texte}")
            print(f"Page {numero} : {len(texte)} caractères extraits")
    finally:
        document.close()

    texte_complet = "\n".join(textes)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(texte_complet, encoding="utf-8")

    print("\nExtraction terminée !")
    print(f"Fichier enregistré : {OUTPUT_PATH}")
    print(f"Total de caractères : {len(texte_complet)}")


if __name__ == "__main__":
    extraire_texte()