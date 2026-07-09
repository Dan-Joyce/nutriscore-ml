## ÉTAPE 1 : CRÉATION DE L’INTERFACE STREAMLIT
# ============================================================
# 1. IMPORTATION DES BIBLIOTHÈQUES
# ============================================================

# Streamlit permet de créer l'interface web de l'application
import streamlit as st

# Pandas permet de créer le tableau de données envoyé au modèle
import pandas as pd

# Joblib permet de charger les objets Machine Learning sauvegardés
import joblib

import altair as alt
# ============================================================
# 2. CONFIGURATION GÉNÉRALE DE L'APPLICATION
# ============================================================

# Cette configuration définit le titre de l'onglet,
# l'icône et la largeur de la page
st.set_page_config(
    page_title="Prédiction du Nutri-Score",
    page_icon="🥗",
    layout="wide"
)


# ============================================================
# 3. CHARGEMENT DU MODÈLE DE MACHINE LEARNING
# ============================================================

# Le modèle Random Forest réalise la prédiction du Nutri-Score
model = joblib.load("models/nutriscore_model.pkl")

# Le LabelEncoder reconvertit la prédiction numérique
# en classe Nutri-Score : a, b, c, d ou e
le = joblib.load("models/label_encoder.pkl")

# La liste des variables garantit que les données saisies
# sont envoyées au modèle dans le même ordre qu'à l'entraînement
features = joblib.load("models/features.pkl")


# ============================================================
# 4. TITRE ET PRÉSENTATION DU PROJET
# ============================================================

st.title("🥗 Prédiction du Nutri-Score")

st.write(
    """
    Cette application utilise un modèle de Machine Learning
    pour prédire le **Nutri-Score d'un produit alimentaire**
    à partir de ses informations nutritionnelles.
    """
)

st.info(
    "Renseignez les valeurs nutritionnelles du produit "
    "pour obtenir une estimation de son Nutri-Score."
)

# ============================================================
# 5. CRÉATION DU FORMULAIRE DE SAISIE
# ============================================================

st.subheader("Informations nutritionnelles du produit")

col1, col2 = st.columns(2)

with col1:
    energy = st.number_input(
        "Énergie pour 100 g",
        min_value=0.0,
        value=500.0,
        step=0.1,
        format="%.4f"
    )

    fat = st.number_input(
        "Matières grasses pour 100 g",
        min_value=0.0,
        value=10.0,
        step=0.1,
        format="%.4f"
    )

    saturated_fat = st.number_input(
        "Acides gras saturés pour 100 g",
        min_value=0.0,
        value=3.0,
        step=0.1,
        format="%.4f"
    )

    sugars = st.number_input(
        "Sucres pour 100 g",
        min_value=0.0,
        value=5.0,
        step=0.1,
        format="%.4f"
    )

with col2:
    salt = st.number_input(
        "Sel pour 100 g",
        min_value=0.0,
        value=1.0,
        step=0.0001,
        format="%.4f"
    )

    glucose = st.number_input(
        "Glucose pour 100 g",
        min_value=0.0,
        value=2.0,
        step=0.1,
        format="%.4f"
    )

    fiber = st.number_input(
        "Fibres pour 100 g",
        min_value=0.0,
        value=3.0,
        step=0.1,
        format="%.4f"
    )

    proteins = st.number_input(
        "Protéines pour 100 g",
        min_value=0.0,
        value=5.0,
        step=0.1,
        format="%.4f"
    )

# ============================================================
# 6. PRÉPARATION DES DONNÉES ET PRÉDICTION
# ============================================================

# La prédiction est exécutée uniquement lorsque l'utilisateur clique sur le bouton
if st.button("🔍 Prédire le Nutri-Score"):

    # Création du tableau avec les valeurs saisies
    input_data = pd.DataFrame(
        [[energy, fat, saturated_fat, sugars, salt, glucose, fiber, proteins]],
        columns=features
    )

    # Prédiction de la classe Nutri-Score
    prediction_encoded = model.predict(input_data)[0]
    prediction = le.inverse_transform([prediction_encoded])[0].upper()

    # Probabilités associées à chaque classe
    probabilities = model.predict_proba(input_data)[0]
    confidence = probabilities[prediction_encoded] * 100

    # Affichage du résultat principal
    st.success(
        f"🥗 Le Nutri-Score prédit pour ce produit est : **{prediction}**"
    )

    # Affichage du niveau de confiance
    st.metric(
        label="Confiance du modèle",
        value=f"{confidence:.2f} %"
    )

    # Préparation des probabilités A, B, C, D, E
    proba_df = pd.DataFrame({
        "Nutri-Score": [classe.upper() for classe in le.classes_],
        "Probabilité (%)": probabilities * 100
    })

       # Identification des deux classes les plus probables
    proba_sorted = proba_df.sort_values(
        by="Probabilité (%)",
        ascending=False
    ).reset_index(drop=True)

    top_score = proba_sorted.loc[0, "Nutri-Score"]
    second_score = proba_sorted.loc[1, "Nutri-Score"]
    top_proba = proba_sorted.loc[0, "Probabilité (%)"]
    second_proba = proba_sorted.loc[1, "Probabilité (%)"]
    ecart = top_proba - second_proba

    # Interprétation automatique de la confiance
    st.subheader(" Interprétation de la prédiction")

    if confidence >= 70:
        st.info(
            f"Le modèle est assez confiant : le Nutri-Score {top_score} "
            f"se distingue clairement des autres classes."
        )
    elif ecart <= 10:
        st.warning(
            f"Prédiction à interpréter avec prudence : le produit est proche "
            f"de la frontière entre les Nutri-Scores {top_score} et {second_score}."
        )
    else:
        st.info(
            f"Le modèle prédit {top_score}, mais avec une confiance modérée."
        )

    # Graphique des probabilités
    st.subheader(" Visualisation des probabilités")

    # Création d'un graphique plus lisible
    chart = alt.Chart(proba_df).mark_bar().encode(
    x=alt.X(
        "Nutri-Score:N",
        sort=["A", "B", "C", "D", "E"],
        title="Nutri-Score",
        axis=alt.Axis(labelAngle=0)
    ),
    y=alt.Y(
        "Probabilité (%):Q",
        title="Probabilité (%)",
        scale=alt.Scale(domain=[0, 100])
    ),
    tooltip=[
        "Nutri-Score:N",
        alt.Tooltip("Probabilité (%):Q", format=".2f")
    ]
)

    st.altair_chart(chart, use_container_width=True)

    # Tableau détaillé
    st.subheader("Détail des probabilités par classe")
    st.dataframe(proba_df, use_container_width=True)



