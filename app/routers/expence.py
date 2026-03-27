from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.schemas import ExpenceSchemas, ExpenceSchemasIn
from app.models.expence import Expence

router = APIRouter(prefix="/expence")

@router.get("/", response_model=list[ExpenceSchemas])
def list_expences(db:Session = Depends(get_db)):
    expences = db.query(Expence).all()
    return expences

# """list all the expenses"""
    
@router.post("/", response_model=ExpenceSchemas, status_code=status.HTTP_201_CREATED)
def save_expences(expence_in: ExpenceSchemasIn, db: Session = Depends(get_db)):
    expence = Expence(**expence_in.dict())
    db.add(expence)
    db.commit()
    db.refresh(expence)
    return expence
