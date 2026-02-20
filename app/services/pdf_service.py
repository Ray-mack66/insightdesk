import pdfplumber

#Récois un pdf et retourne son texte
def extraire_texte(fichier_pdf) -> str:

    texte = ""

    with pdfplumber.open(fichier_pdf) as pdf:
        for page in pdf.pages:
            contenu = page.extract_text()
            if contenu:
                texte += contenu + "\n"
    
    return texte.strip()