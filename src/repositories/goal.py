from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from decimal import Decimal

class GoalRepository:
    def __init__(self, db: AsyncSession):
        self.db = db
        
    async def create_goal(self, firebase_uid: str, water_ml: int, sleep_hours: float, exercise_days: int):
        query = text("SELECT * FROM sp_create_goal(:uid, :water, :sleep, :exercise)")
        result = await self.db.execute(query, {
            "uid": firebase_uid,
            "water": water_ml,
            # Pass float to numeric
            "sleep": Decimal(str(sleep_hours)),
            "exercise": exercise_days
        })
        await self.db.commit()
        return result.mappings().first()
        
    async def get_active_goal(self, firebase_uid: str):
        query = text("SELECT * FROM sp_get_active_goal(:uid)")
        result = await self.db.execute(query, {"uid": firebase_uid})
        return result.mappings().first()
