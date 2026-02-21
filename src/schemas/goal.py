from pydantic import BaseModel, Field
from uuid import UUID
from datetime import datetime
from typing import Optional

class GoalCreate(BaseModel):
    water_ml: int = Field(..., ge=0, description="Daily water goal in ml")
    sleep_hours: float = Field(..., ge=0, le=24, description="Daily sleep goal in hours")
    exercise_days: int = Field(..., ge=0, le=7, description="Weekly exercise days goal")

class GoalResponse(GoalCreate):
    id: Optional[UUID] = Field(None, alias="goals_id")
    profiles_id: Optional[UUID] = None
    is_active: Optional[bool] = Field(True, alias="goal_is_active")
    created_at: Optional[datetime] = Field(None, alias="goal_created_at")

    model_config = {"from_attributes": True, "populate_by_name": True}
        
    @classmethod
    def from_db(cls, db_row):
        """Map db row dictionary to model because fields are aliased sometimes differently in DB"""
        if not db_row: return None
        return cls(
            goals_id=db_row.get("goals_id"),
            profiles_id=db_row.get("profiles_id"),
            water_ml=db_row.get("goal_water_ml"),
            sleep_hours=db_row.get("goal_sleep_hours"),
            exercise_days=db_row.get("goal_exercise_days"),
            goal_is_active=db_row.get("goal_is_active"),
            goal_created_at=db_row.get("goal_created_at")
        )
