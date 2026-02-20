from faker import Faker
from fpdf import FPDF
import os
import random

fake = Faker("fr_FR")

def generer_facture(chemin: str):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    pdf.cell(200, 10, txt="FACTURE", ln=True, align="C")
    pdf.cell(200, 10, txt=f"Client: {fake.name()}", ln=True)
    pdf.cell(200, 10, txt=f"Adresse: {fake.address()}", ln=True)
    pdf.cell(200, 10, txt=f"Date: {fake.date()}", ln=True)
    pdf.cell(200, 10, txt=f"Montant HT: {random.randint(100, 5000)} EUR", ln=True)
    pdf.cell(200, 10, txt=f"TVA 20%: {random.randint(20, 1000)} EUR", ln=True)
    pdf.cell(200, 10, txt=f"Total TTC: {random.randint(120, 6000)} EUR", ln=True)
    pdf.cell(200, 10, txt=f"Paiement: virement bancaire", ln=True)
    pdf.output(chemin)

def generer_contrat(chemin: str):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    pdf.cell(200, 10, txt="CONTRAT DE TRAVAIL", ln=True, align="C")
    pdf.cell(200, 10, txt=f"Entre les parties signataires:", ln=True)
    pdf.cell(200, 10, txt=f"Employeur: {fake.company()}", ln=True)
    pdf.cell(200, 10, txt=f"Salarie: {fake.name()}", ln=True)
    pdf.cell(200, 10, txt=f"Date: {fake.date()}", ln=True)
    pdf.multi_cell(200, 10, txt="Clause 1: Le present contrat est soumis aux dispositions legales en vigueur.")
    pdf.multi_cell(200, 10, txt="Clause 2: Les parties s'engagent a respecter les termes du present accord.")
    pdf.cell(200, 10, txt=f"Signataire: {fake.name()}", ln=True)
    pdf.cell(200, 10, txt=f"Annexe: reglement interieur", ln=True)
    pdf.output(chemin)

def generer_releve(chemin: str):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    pdf.cell(200, 10, txt="RELEVE BANCAIRE", ln=True, align="C")
    pdf.cell(200, 10, txt=f"Compte: {fake.name()}", ln=True)
    pdf.cell(200, 10, txt=f"IBAN: {fake.iban()}", ln=True)
    pdf.cell(200, 10, txt=f"Solde: {random.randint(100, 10000)} EUR", ln=True)
    for _ in range(5):
        pdf.cell(200, 10, txt=f"Virement: {fake.company()} - {random.randint(10, 500)} EUR", ln=True)
    pdf.cell(200, 10, txt=f"Debit total: {random.randint(100, 2000)} EUR", ln=True)
    pdf.cell(200, 10, txt=f"Credit total: {random.randint(100, 3000)} EUR", ln=True)
    pdf.output(chemin)

def generer_dataset(nb_par_type: int = 30, dossier: str = "documents/dataset"):
    os.makedirs(dossier, exist_ok=True)
    
    generateurs = {
        "facture": generer_facture,
        "contrat": generer_contrat,
        "releve_bancaire": generer_releve
    }
    
    total = 0
    for type_doc, fn in generateurs.items():
        for i in range(nb_par_type):
            chemin = f"{dossier}/{type_doc}_{i+1:03d}.pdf"
            fn(chemin)
            total += 1
    
    print(f"{total} PDF generes dans {dossier}/")
    return total