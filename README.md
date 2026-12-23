# AFRICA AI & EMPLOYMENT INTELLIGENCE – SENEGAL

## 1. Présentation du projet

Ce projet personnel de Data Science vise à étudier les transformations potentielles du marché de l'emploi sénégalais face au développement de l'intelligence artificielle.

Il s'intéresse particulièrement à l'exposition des métiers aux technologies d'IA, à l'évolution des tâches professionnelles et aux compétences complémentaires susceptibles de devenir importantes.

## 2. Problématique

Dans quelle mesure l'intelligence artificielle pourrait-elle transformer les métiers et les compétences professionnelles au Sénégal ?

## 3. Objectifs

- Analyser statistiquement le marché de l'emploi au Sénégal.
- Étudier la répartition de l'emploi selon différents critères.
- Identifier les tâches professionnelles potentiellement exposées à l'IA.
- Distinguer les tâches automatisables, assistées et peu affectées.
- Étudier les compétences complémentaires à l'intelligence artificielle.
- Développer un tableau de bord interactif.

## 4. Méthodologie

Le projet suivra plusieurs étapes :

1. Collecte et documentation des données.
2. Nettoyage et préparation des données.
3. Analyse statistique descriptive.
4. Analyse des métiers et des tâches.
5. Étude de l'exposition potentielle à l'IA.
6. Analyse des compétences.
7. Visualisation et interprétation des résultats.

## 5. Sources envisagées

- ANSD : statistiques nationales sur l'emploi.
- Organisation internationale du Travail (OIT).
- O*NET : informations sur les métiers, les tâches et les compétences.

Les sources seront vérifiées et documentées avant leur utilisation.

## 6. Technologies

- Python
- Pandas
- NumPy
- SciPy
- Scikit-learn
- Matplotlib
- Seaborn
- Jupyter Notebook
- Streamlit

## 7. Limites scientifiques

L'exposition d'un métier à l'intelligence artificielle ne signifie pas nécessairement sa disparition.

L'étude cherchera à distinguer les possibilités d'automatisation, d'assistance et de transformation des tâches professionnelles.

Les résultats ne seront pas présentés comme des prévisions certaines de suppressions d'emplois.

## 8. Statut

Projet personnel en cours de développement à des fins d'apprentissage, de recherche et de développement de compétences en Data Science et intelligence artificielle.

## 8. Exécution locale

Activer l'environnement virtuel existant et installer les dépendances uniquement si elles manquent :

```bash
source venv/bin/activate
python -m pip install -r requirements.txt
```

Depuis la racine du projet, les étapes actuellement disponibles sont :

```bash
python pipeline/extraction_enes.py
python pipeline/s02_analyse_statistique.py
python pipeline/s03_visualisation.py
```

Les scripts résolvent leurs chemins à partir de leur emplacement. Les CSV d'indicateurs documentent la page PDF utilisée pour chaque série. Les valeurs sont transcrites du rapport ANSD et doivent être vérifiées dans le document source avant toute mise à jour.

