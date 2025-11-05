from sqlalchemy.orm import Session
from api.models import models, schemas

def create(db: Session, sandwich: schemas.SandwichCreate):
    row = models.Sandwich(**sandwich.dict())
    db.add(row); db.commit(); db.refresh(row)
    return row

def read_all(db: Session):
    return db.query(models.Sandwich).all()

def read_one(db: Session, sandwich_id: int):
    return db.query(models.Sandwich).filter(models.Sandwich.id == sandwich_id).first()

def update(db: Session, sandwich_id: int, sandwich: schemas.SandwichUpdate):
    q = db.query(models.Sandwich).filter(models.Sandwich.id == sandwich_id)
    q.update(sandwich.dict(exclude_unset=True), synchronize_session=False)
    db.commit()
    return q.first()

def delete(db: Session, sandwich_id: int):
    q = db.query(models.Sandwich).filter(models.Sandwich.id == sandwich_id)
    q.delete(synchronize_session=False)
    db.commit()
