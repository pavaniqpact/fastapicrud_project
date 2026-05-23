from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies.database_dependency import get_db
from app.crud.get_user import get_all_users

router = APIRouter()

@router.get("/users")
def fetch_users(
    db: Session = Depends(get_db)
):
    return get_all_users(db)