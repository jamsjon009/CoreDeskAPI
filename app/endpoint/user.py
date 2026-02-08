from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.user import UserOut, UserUpdate
from app.services import user as crud_user
from app.database import get_db
from app.core.permissions import get_current_user
from app.models.user import User

router = APIRouter( prefix="/users", tags=["Users"], dependencies=[Depends(get_current_user)])

# Read all
@router.get("/", response_model=list[UserOut])
def get_all_users( skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_user.get_users(db, skip, limit)

# Read single
@router.get("/{user_id}", response_model=UserOut)
def get_single_user( user_id: int, db: Session = Depends(get_db)):
    db_user = crud_user.get_user(db, user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user

# Update
@router.put("/{user_id}", response_model=UserOut)
def update_user( user_id: int,
    user: UserUpdate,
    db: Session = Depends(get_db)
):
    db_user = crud_user.update_user(db, user_id, user)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user

# Delete
@router.delete("/{user_id}", response_model=UserOut)
def delete_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    db_user = crud_user.delete_user(db, user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user
