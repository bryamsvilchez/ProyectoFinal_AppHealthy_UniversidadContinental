from pydantic import BaseModel, Field, validator
from uuid import UUID
from datetime import datetime
from typing import Optional, Literal

CategoryType = Literal["agua", "sueño", "ejercicio", "ánimo"]

class PostCreate(BaseModel):
    content: str = Field(..., min_length=1)
    category: CategoryType
    image_url: Optional[str] = None

class PostResponse(BaseModel):
    id: UUID = Field(alias="community_id")
    profiles_id: Optional[UUID] = None
    content: str = Field(alias="cp_content")
    category: str = Field(alias="cp_category")
    image_url: Optional[str] = Field(None, alias="cp_image_url")
    is_active: bool = Field(default=True, alias="cp_is_active")
    created_at: datetime = Field(alias="cp_created_at")
    
    # Extended fields from sp_get_all_posts
    likes_count: Optional[int] = 0
    user_liked: Optional[bool] = False
    author_name: Optional[str] = None

    model_config = {"from_attributes": True, "populate_by_name": True}
    
    @classmethod
    def from_db(cls, db_row):
        if not db_row: return None
        return cls(
            community_id=db_row.get("community_id"),
            profiles_id=db_row.get("profiles_id"),
            cp_content=db_row.get("cp_content"),
            cp_category=db_row.get("cp_category"),
            cp_image_url=db_row.get("cp_image_url"),
            cp_is_active=db_row.get("cp_is_active", True),
            cp_created_at=db_row.get("cp_created_at"),
            likes_count=db_row.get("likes_count", 0),
            user_liked=db_row.get("user_liked", False),
            author_name=db_row.get("prof_name")
        )

class LikeResponse(BaseModel):
    action: Literal["added", "removed"]
    likes_count: int
