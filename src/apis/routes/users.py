from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from src.schemas.user import UserResponse, UserUpdate
from src.apis.dependencies import get_current_user
from src.core.database import get_db
from src.repositories.user import UserRepository

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/me", response_model=UserResponse)
async def get_me(current_user: dict = Depends(get_current_user)):
    """Returns the currently authenticated user based on Firebase token."""
    return UserResponse.model_validate(current_user)

@router.put("/me", response_model=UserResponse)
async def update_me(
    user_update: UserUpdate,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Updates name or email of the current user. Only updates provided fields."""
    repo = UserRepository(db)
    
    # We pass the token's uid unconditionally since only the owner can modify
    updated_profile = await repo.update_profile(
        firebase_uid=current_user["firebase_uid"],
        name=user_update.name,
        email=user_update.email
    )
    
    if not updated_profile:
        raise HTTPException(status_code=404, detail="User profile not found")
        
    return UserResponse.model_validate(updated_profile)
