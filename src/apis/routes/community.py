from fastapi import APIRouter, Depends, HTTPException, Path
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from src.schemas.community import PostCreate, PostResponse, LikeResponse
from src.apis.dependencies import get_current_user
from src.core.database import get_db
from src.repositories.community import CommunityRepository

router = APIRouter(prefix="/community", tags=["Community"])

VALID_CATEGORIES = {"agua", "sueño", "ejercicio", "ánimo"}

@router.post("/posts", response_model=PostResponse)
async def create_post(
    post_data: PostCreate,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Creates a new community post."""
    if post_data.category not in VALID_CATEGORIES:
        raise HTTPException(status_code=422, detail=f"Category must be one of {VALID_CATEGORIES}")
        
    repo = CommunityRepository(db)
    post = await repo.create_post(
        firebase_uid=current_user["firebase_uid"],
        content=post_data.content,
        category=post_data.category,
        image_url=post_data.image_url
    )
    return PostResponse.from_db(post)

@router.get("/posts", response_model=List[PostResponse])
async def get_all_posts(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Gets all active community posts with likes counts attached."""
    repo = CommunityRepository(db)
    posts = await repo.get_all_posts(
        firebase_uid=current_user["firebase_uid"]
    )
    return [PostResponse.from_db(p) for p in posts]

@router.get("/posts/category/{cat}", response_model=List[PostResponse])
async def get_posts_by_category(
    cat: str = Path(..., description="Categoría a buscar"),
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Gets active community posts filtered by category."""
    if cat not in VALID_CATEGORIES:
        raise HTTPException(status_code=422, detail=f"Category must be one of {VALID_CATEGORIES}")
        
    repo = CommunityRepository(db)
    posts = await repo.get_posts_by_category(
        category=cat,
        firebase_uid=current_user["firebase_uid"]
    )
    return [PostResponse.from_db(p) for p in posts]

@router.patch("/posts/{post_id}/deactivate")
async def deactivate_post(
    post_id: str,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Deactivates a post. Caller must be the owner."""
    repo = CommunityRepository(db)
    try:
        post = await repo.deactivate_post(
            firebase_uid=current_user["firebase_uid"],
            community_id=post_id
        )
        if not post:
            raise HTTPException(status_code=403, detail="Post not found or you are not the owner")
        return {"status": "success", "message": "Post deactivated"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.patch("/posts/{post_id}/restore")
async def restore_post(
    post_id: str,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Restores a deactivated post. Caller must be the owner."""
    repo = CommunityRepository(db)
    try:
        post = await repo.restore_post(
            firebase_uid=current_user["firebase_uid"],
            community_id=post_id
        )
        if not post:
            raise HTTPException(status_code=403, detail="Post not found or you are not the owner")
        return {"status": "success", "message": "Post restored"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/posts/{post_id}/like", response_model=LikeResponse)
async def toggle_like(
    post_id: str,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Toggles a like on a post. Returns action ('added' or 'removed') and total likes_count."""
    repo = CommunityRepository(db)
    try:
        result = await repo.toggle_like(
            firebase_uid=current_user["firebase_uid"],
            community_id=post_id
        )
        if not result:
            raise HTTPException(status_code=404, detail="Post not found")
            
        return LikeResponse(
            action=result["action"],
            likes_count=result["likes_count"]
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
