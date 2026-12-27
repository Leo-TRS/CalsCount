from fastapi import FastAPI, HTTPException, status, Path
from typing import Optional
from pydantic import BaseModel
from db import total_du_jour, ajouter_aliment, lister_aliments

app = FastAPI()

# Modèle pydantic pour aliment:
class Aliment(BaseModel):
    nom: str | None = None
    calories: float 
    proteines: float | None = None 
    glucides: float | None = None
    lipides: float | None = None 
    fibres: float | None = None


@app.get("/")
def root():
    return{"yoyoyo" : "Salut"}

# Methode GET qui recupère le total du jour depuis db.py
@app.get("/total/{date}")
def get_total(date:str = Path(..., description="Table total du jour")):
    return total_du_jour(date)

# Methode POST qui envoie les data de l'aliment depuis db.py
@app.post("/aliments")
def creer_aliment(aliment:Aliment):
    ajouter_aliment(aliment.nom ,aliment.calories, aliment.proteines, aliment.glucides, aliment.lipides, aliment.fibres)
    return {"message" : "aliment ajouté"}

# GET aliments
@app.get("/aliments")
def lire_aliment():
    return lister_aliments()

# POST repas 

# POST(/repas/{repas_id}/aliments)

# GET(repas/{date})