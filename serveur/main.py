from fastapi import FastAPI, HTTPException, status, Path
from typing import Optional
from pydantic import BaseModel
from db import total_du_jour

app = FastAPI()

@app.get("/")
def root():
    return{"yoyoyo" : "Salut"}

@app.get("/total/{date}")
def get_total(date:str = Path(..., description="Table total du jour")):
    return total_du_jour(date)