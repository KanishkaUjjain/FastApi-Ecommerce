from fastapi import HTTPException, status
from .. import models, hashing,schemas
from sqlalchemy.orm import Session



def create(request: schemas.User, db: Session):
    request.password = hashing.Hash().bcrypt(request.password)
    new_user = models.User(**request.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def show(id: int, db):
    user = db.query(models.User).filter(models.User.Id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"User with the id {id} is not available ")
    return user