def classifier_document(texte: str) -> dict:
    import unicodedata
    t = texte.lower().replace(chr(10), ' ')
    texte_lower = ''.join(c for c in unicodedata.normalize('NFD', t) if unicodedata.category(c) != 'Mn')
    categories = {
        'bulletin_salaire': ['bulletin', 'salaire', 'matricule', 'emploi', 'periode', 'siret', 'brut', 'net'],
        'facture': ['facture', 'montant', 'tva', 'ttc', 'paiement', 'client', 'total'],
        'contrat': ['contrat', 'clause', 'signataire', 'accord', 'engagement', 'parties'],
        'releve_bancaire': ['solde', 'virement', 'iban', 'debit', 'credit', 'compte', 'bancaire'],
        'cv': ['formation', 'competences', 'experience', 'diplome', 'universite', 'stage', 'langues']
    }
    scores = {}
    for categorie, mots_cles in categories.items():
        scores[categorie] = sum(1 for mot in mots_cles if mot in texte_lower)
    meilleure = max(scores, key=scores.get)
    score_max = scores[meilleure]
    if score_max == 0:
        return {'type': 'inconnu', 'confiance': 0.0, 'scores': scores}
    confiance = round(score_max / len(categories[meilleure]), 2)
    return {'type': meilleure, 'confiance': confiance, 'scores': scores}
