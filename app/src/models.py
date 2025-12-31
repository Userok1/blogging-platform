from pydantic import (
    BaseModel, 
    ConfigDict, 
)
from datetime import datetime
from typing import Union, List
from datetime import datetime


class PostReturn(BaseModel):
    id: int
    title: str
    content: str
    category: str
    tags: List[str]
    createdAt: datetime
    updatedAt: Union[datetime, None]
    
    model_config = ConfigDict(from_attributes=True)
    

class PostCreate(BaseModel):
    title: str
    content: str
    category: str
    tags: List[str]
    
    model_config = ConfigDict(from_attributes=True)


class PostUpdate(BaseModel):
    title: str
    content: str
    category: str
    tags: List[str]
    
    model_config = ConfigDict(from_attributes=True)
    

if __name__ == '__main__':
    pass