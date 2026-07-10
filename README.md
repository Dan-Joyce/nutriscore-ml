# Prédiction du Nutri-Score par Machine Learning

## Présentation du projet

Ce projet de Data Science et de Machine Learning a pour objectif de prédire le Nutri-Score d'un produit alimentaire à partir de ses caractéristiques nutritionnelles.

À partir de données issues d'Open Food Facts, le projet couvre l'ensemble d'un pipeline de Machine Learning : préparation et exploration des données, sélection des variables, entraînement et évaluation du modèle, sauvegarde des artefacts, puis développement d'une application interactive de prédiction.

L'application permet à un utilisateur de renseigner les valeurs nutritionnelles d'un produit pour 100 g et d'obtenir :

- le Nutri-Score prédit, de A à E ;
- le niveau de confiance du modèle ;
- la probabilité associée à chaque classe ;
- une interprétation spécifique lorsque le produit se situe à la frontière entre deux classes.

## Aperçu de l’application

L’application Streamlit permet de saisir les caractéristiques nutritionnelles d’un produit, d’obtenir une prédiction du Nutri-Score et d’analyser le niveau de confiance du modèle.

### Saisie des caractéristiques nutritionnelles

![Formulaire de saisie de l'application Streamlit](assets/streamlit_form.png)

### Prédiction et niveau de confiance

![Prédiction du Nutri-Score et niveau de confiance](assets/streamlit_prediction.png)

### Analyse des probabilités par classe

![Visualisation des probabilités par classe](assets/streamlit_probabilities.png)


## Objectifs

- Nettoyer et préparer un jeu de données nutritionnelles réel.
- Analyser les variables influençant la classification du Nutri-Score.
- Construire un modèle de classification multiclasse.
- Évaluer les performances du modèle par classe.
- Déployer le modèle dans une application interactive.
- Rendre les prédictions plus transparentes grâce aux probabilités par classe et à la gestion des cas incertains.

## Données utilisées

Les données proviennent d'Open Food Facts et contiennent des informations nutritionnelles sur des produits alimentaires.

Le fichier CSV original n'est pas inclus dans ce dépôt en raison de sa taille. Il est volontairement exclu du versionnement Git.

Les principales variables utilisées par le modèle sont :

- énergie pour 100 g ;
- matières grasses pour 100 g ;
- acides gras saturés pour 100 g ;
- sucres pour 100 g ;
- sel pour 100 g ;
- glucose pour 100 g ;
- fibres pour 100 g ;
- protéines pour 100 g.

La variable cible correspond au Nutri-Score, réparti en cinq classes : A, B, C, D et E.

## Pipeline de Machine Learning

Le projet suit les principales étapes suivantes :

1. Importation et exploration du jeu de données.
2. Nettoyage et traitement des valeurs manquantes.
3. Sélection et préparation des variables nutritionnelles.
4. Encodage de la variable cible.
5. Séparation des données d'entraînement et de test.
6. Entraînement du modèle de classification.
7. Évaluation globale et analyse des performances par classe.
8. Sauvegarde du modèle et des objets nécessaires à l'inférence.
9. Intégration du modèle dans une application interactive.

## Performances du modèle

Le modèle atteint une accuracy globale de 93 % sur le jeu de test.

| Nutri-Score | Précision | Rappel | F1-score |
|---|---:|---:|---:|
| A | 0,96 | 0,94 | 0,95 |
| B | 0,88 | 0,88 | 0,88 |
| C | 0,91 | 0,93 | 0,92 |
| D | 0,94 | 0,96 | 0,95 |
| E | 0,96 | 0,94 | 0,95 |
| Moyenne pondérée | 0,93 | 0,93 | 0,93 |

Ces résultats montrent de bonnes performances globales sur les cinq classes. La classe B présente les résultats les plus modérés, avec un F1-score de 0,88, tandis que les classes A, D et E atteignent un F1-score de 0,95.

## Application de prédiction

L'application charge le modèle entraîné ainsi que les artefacts nécessaires à la prédiction.

L'utilisateur renseigne les caractéristiques nutritionnelles d'un produit. L'application affiche ensuite :

- la classe prédite ;
- la confiance associée à la prédiction ;
- la distribution des probabilités entre les classes A à E ;
- une visualisation graphique des probabilités ;
- une interprétation des prédictions incertaines.

Lorsque deux classes obtiennent des probabilités proches, l'application signale que le produit se situe près d'une frontière de décision. Cette approche permet d'éviter de présenter une prédiction incertaine comme une décision absolue.

## Structure du projet

```text
nutriscore-ml/
├── docs/
│   └── presentation.pdf
├── models/
│   ├── features.pkl
│   ├── label_encoder.pkl
│   └── nutriscore_model.pkl
├── notebooks/
│   └── notebook_nutriscore.ipynb
├── .gitignore
├── app.py
├── README.md
└── requirements.txt