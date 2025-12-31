from fastapi import APIRouter, status, Depends, Body, Path, Query
from fastapi.exceptions import HTTPException
from typing import Annotated, List, Union
from sqlalchemy import select, and_, cast, String
from sqlalchemy.orm import Session

from app.src.models import PostCreate, PostReturn, PostUpdate
from app.src.utils import save_in_db, read_from_db, update_in_db
from app.database.database import get_db
from app.database.models import PostModel

router = APIRouter(
    prefix="/posts",
)


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=PostReturn)
async def create_post(
    post: Annotated[PostCreate, Body()], 
    db: Annotated[Session, Depends(get_db)],
) -> PostReturn:
    post_in_db_model = PostModel(**post.model_dump())
    post_from_db: PostModel = save_in_db(post_in_db_model, db)

    return PostReturn.model_validate(post_from_db)


@router.get("/", status_code=status.HTTP_200_OK, response_model=List[PostReturn])
async def read_posts(
    db: Annotated[Session, Depends(get_db)],
    title: Annotated[Union[str, None], Query(description="Posts with title")] = None, 
    content: Annotated[Union[str, None], Query(description="Posts with content")] = None, 
    category: Annotated[Union[str, None], Query(description="Posts with category")] = None, 
    tag: Annotated[Union[str, None], Query(description="Tag to filter data")] = None, 
) -> List[PostReturn]:

    filters = []
    if title:
        filters.append(PostModel.title.icontains(title))
    if content:
        filters.append(PostModel.content.icontains(content))
    if category:
        filters.append(PostModel.category.icontains(category))
    if tag:
        filters.append(cast(PostModel.tags, String).icontains(tag))

    select_stmt = select(PostModel).where(
        and_(
            True, *filters
        )
    )
    posts = db.execute(select_stmt).scalars().all()
    return [PostReturn.model_validate(post) for post in posts]


@router.get("/{post_id}", status_code=status.HTTP_200_OK, response_model=PostReturn)
async def read_post(
    post_id: Annotated[int, Path(gt=0, description="id should be greater than 0")], 
    db: Annotated[Session, Depends(get_db)]
) -> PostReturn:
    post: PostModel = read_from_db(post_id, db)
    if post is None:
        raise HTTPException(
            status_code=404,
            detail="Post not found!"
        )
    return PostReturn.model_validate(post)


@router.put("/{post_id}", status_code=status.HTTP_200_OK, response_model=PostReturn)
async def update_post(
    post_id: Annotated[int, Path(gt=0, description="id should be greater than 0")], 
    post_update: Annotated[PostUpdate, Body()],
    db: Annotated[Session, Depends(get_db)]
) -> PostReturn:
    post_old: PostModel = read_from_db(post_id, db)
    if post_old is None:
        raise HTTPException(
            status_code=404,
            detail="Post not found!"
        )
    res: PostModel = update_in_db(post_old, post_update, db)
    return PostReturn.model_validate(res)


@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_post(
    post_id: Annotated[int, Path(gt=0, description="id should be greater than 0")],
    db: Annotated[Session, Depends(get_db)]
):
    post = read_from_db(post_id, db)
    if post is None:
        raise HTTPException(
            status_code=404,
            detail="Post not found!"
        )
    with db.begin():
        db.delete(post)
        

if __name__ == '__main__':
    pass