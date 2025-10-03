from fastapi import FastAPI, Depends, HTTPException, status
from . import models, schemas
from .database import engine, get_db
from sqlalchemy.orm import Session
from typing import List


models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/categories", response_model=List[schemas.CategoryOut])
def get_category(db: Session=Depends(get_db)):
    categories = db.query(models.Category).all()
    return categories

@app.get("/categories/{id}", response_model=schemas.CategoryOut)
def get_category(id: int, db: Session=Depends(get_db)):
    category = db.query(models.Category).filter(models.Category.id == id).first()

    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return category

@app.post("/categories", status_code=status.HTTP_201_CREATED)
def create_category(category: schemas.CategoryCreate, db: Session=Depends(get_db)):
    new_category = models.Category(**category.model_dump(), created_by=1, updated_by=1)
    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    return new_category

@app.get("/items", response_model=List[schemas.ItemOut])
def get_item(db: Session=Depends(get_db)):
    items = db.query(models.Item).all()
    return items

@app.post("/items", status_code=status.HTTP_201_CREATED)
def create_item(item: schemas.ItemCreate, db: Session=Depends(get_db)):
    new_item = models.Item(**item.model_dump(), created_by=1, updated_by=1)
    db.add(new_item)
    db.commit()
    db.refresh(new_item)

    return new_item

@app.get("/")
def root():
    return {"message": "Hello World"}