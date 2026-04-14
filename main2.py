from fastapi import FastAPI
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models2, schemas2
from database2 import engine, SessionLocal
from typing import List
from sqlalchemy.orm import joinedload

models2.Base.metadata.create_all(bind=engine)
app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post('/estudantes/', response_model=schemas2.Estudante)
def criar_estudante(
    estudante: schemas2.EstudanteCreate,
    db: Session = Depends(get_db)
):
    db_estudante = models2.Estudante(
        nome = estudante.nome,
        perfil = models2.Perfil(**estudante.perfil.dict())
    )

    db.add(db_estudante)
    db.commit()
    db.refresh(db_estudante)
    return db_estudante

@app.get('/estudantes/', response_model=List[schemas2.Estudante])
def listar_estudantes(db: Session = Depends(get_db)):
    estudantes = db.query(models2.Estudante).options(
        joinedload(models2.Estudante.perfil)
    ).all()
    return estudantes
