from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()


class Document(Base):

    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    nom_fichier = Column(String, nullable=False)
    taille = Column(Integer)
    type_document = Column(String)
    confiance = Column(Float)
    nb_caracters = Column(Integer)
    texte_extrait = Column(String)
    data_analyse = Column(DateTime, default=datetime.utcnow)