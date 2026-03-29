from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.sql.expression import func

from database import engine, get_db, Base
from models import Advice
from schemas import AdviceCreate, AdviceResponse

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Advicer API")


@app.post("/api/advice", response_model=AdviceResponse)
def create_advice(advice: AdviceCreate, db: Session = Depends(get_db)):
    db_advice = Advice(text=advice.text)
    db.add(db_advice)
    db.commit()
    db.refresh(db_advice)
    return db_advice


@app.get("/api/advice", response_model=AdviceResponse)
def get_random_advice(db: Session = Depends(get_db)):
    advice = db.query(Advice).order_by(func.random()).first()
    if not advice:
        raise HTTPException(status_code=404, detail="No advices found. Add some first!")
    return advice
