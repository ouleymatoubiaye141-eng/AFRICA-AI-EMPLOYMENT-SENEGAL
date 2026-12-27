# Documentation des sources de données

## Source 1 : ENES – ANSD

- Organisme : Agence nationale de la Statistique et de la Démographie (ANSD)
- Pays : Sénégal
- Enquête : Enquête nationale sur l'emploi au Sénégal (ENES)
- Période retenue : Deuxième trimestre 2026
- Publication : Septembre 2026
- Type de données : Statistiques agrégées
- Format de la publication : PDF

### Objectifs de la source

Étudier :
- Le niveau d'activité.
- Le taux d'emploi.
- Le taux de chômage.
- Les différences selon le sexe.
- Les différences selon l'âge.
- Les différences selon le milieu de résidence.

### Accès

Page officielle :
https://www.ansd.sn/Indicateur/enquete-emploi

Rapport :
https://www.ansd.sn/sites/default/files/2026-09/Rapport_ENES_T2_2026_version-ok-dssscv.pdf

### Limites

Cette publication contient des statistiques agrégées.
Elle ne remplace pas les microdonnées individuelles.

Les résultats devront être interprétés selon les définitions
et la méthodologie de l'ANSD.

## Source 2 : OIT – GenAI Occupational Exposure Index 2025

- Organisme : Organisation internationale du Travail (OIT)
- Publication : Generative AI and Jobs: A Refined Global Index of Occupational Exposure
- Référence : ILO Working Paper 140
- Date de publication : 20 mai 2025
- Auteurs : Paweł Gmyrek, Janine Berg, Karol Kamiński,
  Filip Konopczyński, Agnieszka Ładna, Balint Nafradi,
  Konrad Rosłaniec et Marek Troszyński.
- DOI : 10.54394/HETP0387
- Classification : ISCO-08
- Fichier local : data/reference/ilo/scores_genai_oit_2025.xlsx

### Méthodologie

L'étude combine des évaluations de tâches, des contributions
d'experts et des prédictions de modèles d'intelligence artificielle.

Le fichier contient 3 265 tâches réparties sur 427 professions.

- 3 219 scores sont issus de la moyenne des prédictions GPT-4o
  et Gemini Flash 1.5.
- 46 scores ont été définis après réconciliation par des experts.
- Les scores vont de 0 à 1.

### Interprétation

Les scores mesurent le potentiel technique d'exposition des tâches
à l'IA générative. Ils ne représentent pas une probabilité de
suppression d'emploi.

Les catégories d'exposition professionnelle sont construites
à partir de la moyenne et de l'écart-type des scores des tâches.

### Limites pour AFRICA AI EMPLOYMENT

- Les évaluations initiales s'appuient notamment sur des données
  professionnelles polonaises.
- Les résultats ne constituent pas une mesure directe de
  l'exposition des travailleurs sénégalais.
- Les prédictions générées par les modèles doivent être distinguées
  des évaluations issues de la réconciliation experte.
- L'adoption réelle de l'IA dépend également du contexte économique,
  des infrastructures, des compétences et de l'organisation du travail.

### Accès

Publication officielle :
https://www.ilo.org/publications/generative-ai-and-jobs-refined-global-index-occupational-exposure

Dépôt des données et dictionnaire :
https://github.com/pgmyrek/2025_GenAI_scores_ISCO08

DOI :
https://doi.org/10.54394/HETP0387
