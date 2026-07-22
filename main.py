from fastapi import FastAPI, Depends, HTTPException
from database import Base, engine
import models

app = FastAPI()

@app.get("/")
def root():
    return{"Messahe": ".."}