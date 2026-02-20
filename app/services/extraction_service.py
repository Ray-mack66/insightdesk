import re

def extraire_informations(texte: str, type_document: str) -> dict:
    texte_lower = texte.lower()
    if type_document == "bulletin_salaire":
        return extraire_bulletin(texte, texte_lower)
    elif type_document == "facture":
        return extraire_facture(texte, texte_lower)
    elif type_document == "releve_bancaire":
        return extraire_releve(texte, texte_lower)
    else:
        return {}

def extraire_bulletin(texte: str, texte_lower: str) -> dict:
    infos = {}

    # Format: "salaire de base 65.00 12.3800 804.70"
    base = re.search(r'salaire de base[\d\s.]+?([\d]+\.[\d]+)\s*$', texte_lower, re.MULTILINE)
    if base:
        infos["salaire_base"] = base.group(1)

    # Matricule
    matricule = re.search(r'matricule\s*[:\s]*(\w+)', texte_lower)
    if matricule:
        infos["matricule"] = matricule.group(1)

    # Periode format "09/06/2025"
    periode = re.search(r'(\d{2}/\d{2}/\d{4})', texte)
    if periode:
        infos["periode"] = periode.group(1)

    # Siret
    siret = re.search(r'siret\s*[:\s]*(\d[\d\s]+)', texte_lower)
    if siret:
        infos["siret"] = siret.group(1).strip()

    return infos

def extraire_facture(texte: str, texte_lower: str) -> dict:
    infos = {}
    total = re.search(r'total\s*[:\s]\s*(\d+[.,]\d+)', texte_lower)
    if total:
        infos["montant_total"] = total.group(1)
    return infos

def extraire_releve(texte: str, texte_lower: str) -> dict:
    infos = {}
    solde = re.search(r'solde\s*[:\s]\s*(\d+[.,]\d+)', texte_lower)
    if solde:
        infos["solde"] = solde.group(1)
    return infos