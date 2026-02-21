from fastapi import APIRouter, Depends, HTTPException
from typing import List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from src.schemas.habit import HabitCreate, HabitResponse, HabitInsightResponse
from src.apis.dependencies import get_current_user
from src.core.database import get_db
from src.repositories.habit import HabitRepository

router = APIRouter(prefix="/habits", tags=["Habits"])

@router.post("/", response_model=HabitResponse)
async def create_habit(
    habit_data: HabitCreate,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Registers a daily habit (upsert) for the provided date."""
    repo = HabitRepository(db)
    
    # Validating mood
    if habit_data.mood not in [1, 2, 3]:
        raise HTTPException(status_code=422, detail="Mood must be 1 (mal), 2 (neutral), or 3 (bien)")
    
    new_habit = await repo.create_daily_habit(
        firebase_uid=current_user["firebase_uid"],
        dt=habit_data.date,
        water_ml=habit_data.water_ml,
        sleep_hours=habit_data.sleep_hours,
        exercise_min=habit_data.exercise_min,
        mood=habit_data.mood
    )
    return HabitResponse.from_db(new_habit)

@router.get("/today", response_model=HabitResponse | Dict[str, Any])
async def get_today_habit(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Gets the habit record for today. Returns {} if none exists."""
    repo = HabitRepository(db)
    habit = await repo.get_today_habit(
        firebase_uid=current_user["firebase_uid"]
    )
    if not habit:
        return {}
    return HabitResponse.from_db(habit)

@router.get("/history/7days", response_model=List[HabitResponse])
async def get_history_7days(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Gets the habits history for the last 7 days."""
    repo = HabitRepository(db)
    habits = await repo.get_habits_last_7_days(
        firebase_uid=current_user["firebase_uid"]
    )
    return [HabitResponse.from_db(h) for h in habits]

@router.get("/history/30days", response_model=List[HabitResponse])
async def get_history_30days(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Gets the habits history for the last 30 days."""
    repo = HabitRepository(db)
    habits = await repo.get_habits_last_30_days(
        firebase_uid=current_user["firebase_uid"]
    )
    return [HabitResponse.from_db(h) for h in habits]

@router.get("/insight", response_model=HabitInsightResponse)
async def get_insight(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Gets the weekly insight containing averages, trends, and dominant mood."""
    repo = HabitRepository(db)
    insight = await repo.get_weekly_insight(
        firebase_uid=current_user["firebase_uid"]
    )
    
    # If no data is available, insight might be None or filled with Nones
    if not insight or insight.get("avg_water_ml") is None:
        return HabitInsightResponse()

    return HabitInsightResponse(
        avg_water_ml=float(insight.get("avg_water_ml", 0)),
        avg_sleep_hours=float(insight.get("avg_sleep_hours", 0)),
        exercise_days_count=int(insight.get("exercise_days_count", 0)),
        dominant_mood=insight.get("dominant_mood"),
        sleep_trend=insight.get("sleep_trend")
    )
