import os
import pickle
import pdfplumber
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

# Chemins pour sauvegarder le modèle entraîné
MODEL_PATH = "model/classifier.pkl"
VECTORIZER_PATH = "model/vectorizer.pkl"

def lire_pdf(chemin: str) -> str:
    texte = ""
    with pdfplumber.open(chemin) as pdf:
        for page in pdf.pages:
            contenu = page.extract_text()
            if contenu:
                texte += contenu + " "
    return texte.lower().strip()

def charger_dataset(dossier: str = "documents/dataset") -> tuple:
    textes = []
    labels = []

    for nom_fichier in os.listdir(dossier):
        if not nom_fichier.endswith(".pdf"):
            continue

        chemin = os.path.join(dossier, nom_fichier)

        # Le label vient du nom du fichier
        # ex: facture_001.pdf → facture
        if nom_fichier.startswith("facture"):
            label = "facture"
        elif nom_fichier.startswith("contrat"):
            label = "contrat"
        elif nom_fichier.startswith("releve"):
            label = "releve_bancaire"
        else:
            continue

        texte = lire_pdf(chemin)
        if texte:
            textes.append(texte)
            labels.append(label)

    return textes, labels

def entrainer_modele() -> dict:
    os.makedirs("model", exist_ok=True)

    # 1. Charger les données
    print("Chargement du dataset...")
    textes, labels = charger_dataset()
    print(f"{len(textes)} documents charges")

    # 2. Vectorisation TF-IDF
    # Transforme chaque texte en vecteur de nombres
    vectorizer = TfidfVectorizer(max_features=500)
    X = vectorizer.fit_transform(textes)
    y = labels

    # 3. Séparer en train/test (80% train, 20% test)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # 4. Entraîner le modèle
    print("Entrainement...")
    modele = RandomForestClassifier(n_estimators=100, random_state=42)
    modele.fit(X_train, y_train)

    # 5. Evaluer
    y_pred = modele.predict(X_test)
    rapport = classification_report(y_test, y_pred, output_dict=True)

    # 6. Sauvegarder le modèle
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(modele, f)
    with open(VECTORIZER_PATH, "wb") as f:
        pickle.dump(vectorizer, f)

    print("Modele sauvegarde !")
    return {
        "nb_documents": len(textes),
        "precision_globale": round(rapport["accuracy"], 2),
        "rapport": rapport
    }

def predire(texte: str) -> dict:
    if not os.path.exists(MODEL_PATH):
        return {"erreur": "Modele non entraine"}

    with open(MODEL_PATH, "rb") as f:
        modele = pickle.load(f)
    with open(VECTORIZER_PATH, "rb") as f:
        vectorizer = pickle.load(f)

    X = vectorizer.transform([texte])
    prediction = modele.predict(X)[0]
    probabilites = modele.predict_proba(X)[0]
    confiance = round(max(probabilites), 2)

    return {
        "type": prediction,
        "confiance": confiance
    }