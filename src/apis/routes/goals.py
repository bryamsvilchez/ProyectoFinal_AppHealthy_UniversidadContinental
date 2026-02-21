from fastapi import APIRouter, Depends
from typing import Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from src.schemas.goal import GoalCreate, GoalResponse
from src.apis.dependencies import get_current_user
from src.core.database import get_db
from src.repositories.goal import GoalRepository

router = APIRouter(prefix="/goals", tags=["Goals"])

@router.post("/", response_model=GoalResponse)
async def create_goal(
    goal_data: GoalCreate,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Creates a new goal and automatically deactivates previous ones."""
    repo = GoalRepository(db)
    new_goal = await repo.create_goal(
        firebase_uid=current_user["firebase_uid"],
        water_ml=goal_data.water_ml,
        sleep_hours=goal_data.sleep_hours,
        exercise_days=goal_data.exercise_days
    )
    return GoalResponse.from_db(new_goal)

@router.get("/active", response_model=GoalResponse | Dict[str, Any])
async def get_active_goal(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Gets the active goal for the current user. Returns {} if none exists."""
    repo = GoalRepository(db)
    active_goal = await repo.get_active_goal(
        firebase_uid=current_user["firebase_uid"]
    )
    if not active_goal:
        return {}
    return GoalResponse.from_db(active_goal)
