from pydantic import BaseModel, Field
from uuid import UUID
from datetime import date, datetime
from typing import Optional

class HabitCreate(BaseModel):
    date: date
    water_ml: int = Field(..., ge=0)
    sleep_hours: float = Field(..., ge=0, le=24)
    exercise_min: int = Field(..., ge=0)
    mood: int = Field(..., ge=1, le=3, description="1=mal, 2=neutral, 3=bien")

class HabitResponse(HabitCreate):
    id: Optional[UUID] = Field(None, alias="dailyhabits_id")
    profiles_id: Optional[UUID] = None
    created_at: Optional[datetime] = Field(None, alias="d_created_at")

    model_config = {"from_attributes": True, "populate_by_name": True}
    
    @classmethod
    def from_db(cls, db_row):
        if not db_row: return None
        return cls(
            dailyhabits_id=db_row.get("dailyhabits_id"),
            profiles_id=db_row.get("profiles_id"),
            date=db_row.get("d_date"),
            water_ml=db_row.get("d_water_ml"),
            sleep_hours=db_row.get("d_sleep_hours"),
            exercise_min=db_row.get("d_exercise_min"),
            mood=db_row.get("d_mood"),
            d_created_at=db_row.get("d_created_at")
        )

class HabitInsightResponse(BaseModel):
    avg_water_ml: Optional[float] = 0.0
    avg_sleep_hours: Optional[float] = 0.0
    exercise_days_count: Optional[int] = 0
    dominant_mood: Optional[int] = None
    sleep_trend: Optional[str] = None
