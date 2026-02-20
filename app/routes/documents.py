from fileinput import filename

from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.orm import Session
import tempfile
import os
import unicodedata

from app.database import get_db
from app.models.document import Document
from app.services.classifier_service import classifier_document
from app.services.pdf_service import extraire_texte
from app.services.extraction_service import extraire_informations
from app.services.dataset_generator import generer_dataset
from app.services.ml_service import entrainer_modele, predire


router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)

# Récois un pdf, extrait son texte et le retourne
@router.post("/upload")
async def upload_document(fichier: UploadFile = File(...), db: Session = Depends(get_db)):

    if not fichier.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Le fichier doit être un pdf")
    
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        contenu = await fichier.read()
        tmp.write(contenu)
        tmp_path = tmp.name

    try:
        # Extraction du texte
        texte = extraire_texte(tmp_path)

        # Classification
        resultat = classifier_document(texte)
        informations = extraire_informations(texte, resultat["type"])

        doc = Document(
            nom_fichier=fichier.filename,
            taille=len(contenu),
            type_document=resultat["type"],
            confiance=resultat["confiance"],
            nb_caracters=len(texte),
            texte_extrait=texte[:1000]
        )
        db.add(doc)
        db.commit()
        db.refresh(doc)


        return{
            "id": doc.id,
            "fichier": fichier.filename,
            "nb_caractères": len(texte),
            "classification": resultat,
            "informations extraites": informations,
            "sauvegarde": True
        }
    finally:
        os.unlink(tmp_path)


@router.post("/generer-dataset")
def generer_dataset_endpoint(nb_par_type: int = 30):

    total = generer_dataset(nb_par_type=nb_par_type)

    return{
        "message": f"{total} PDG générés avec succès",
        "dossier": "documents/dataset",
        "repartition": {
            "facture":nb_par_type,
            "contrats": nb_par_type,
            "releves_bancaires": nb_par_type
        }
    }

@router.post("/entrainer")
def entrainer():
    """
    Entraîne le modèle ML sur le dataset généré
    """
    resultat = entrainer_modele()
    return resultat

@router.post("/predire-ml")
async def predire_ml(fichier: UploadFile = File(...)):
    """
    Classifie un PDF avec le modèle ML entraîné
    """
    if not fichier.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Le fichier doit être un PDF")

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        contenu = await fichier.read()
        tmp.write(contenu)
        tmp_path = tmp.name

    try:
        texte = extraire_texte(tmp_path)
        resultat = predire(texte)
        return {
            "fichier": fichier.filename,
            "prediction_ml": resultat
        }
    finally:
        os.unlink(tmp_path)