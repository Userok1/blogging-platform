from sqlalchemy.orm import Session
from sqlalchemy import select, update
from typing import Any, List
from fastapi import HTTPException

from app.database.models import PostModel
from app.src.models import PostUpdate, PostCreate


def save_in_db(post: PostModel, db: Session) -> PostModel:
    with db.begin():
        db.add(post)
        db.flush()

        return post


def read_from_db(post_id: int, db: Session) -> PostModel:
    with db.begin():
        stmt = select(PostModel).where(PostModel.id == post_id)
        res = db.execute(stmt).scalars().first()
        return res
    

def update_in_db(obj: PostModel, new_obj: PostUpdate, db: Session) -> PostModel:
    updated_data = new_obj.model_dump()
    with db.begin():
        for attr, value in updated_data.items():
            if hasattr(obj, attr):
                setattr(obj, attr, value)
        
    return obj