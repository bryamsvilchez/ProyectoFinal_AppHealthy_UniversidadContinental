from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from datetime import date
from decimal import Decimal

class HabitRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_daily_habit(self, firebase_uid: str, dt: date, water_ml: int, sleep_hours: float, exercise_min: int, mood: int):
        query = text("SELECT * FROM sp_create_daily_habit(:uid, :dt, :water, :sleep, :exercise, :mood)")
        result = await self.db.execute(query, {
            "uid": firebase_uid,
            "dt": dt,
            "water": water_ml,
            "sleep": Decimal(str(sleep_hours)),
            "exercise": exercise_min,
            "mood": mood
        })
        await self.db.commit()
        return result.mappings().first()

    async def get_today_habit(self, firebase_uid: str):
        query = text("SELECT * FROM sp_get_today_habit(:uid)")
        result = await self.db.execute(query, {"uid": firebase_uid})
        return result.mappings().first()

    async def get_habits_last_7_days(self, firebase_uid: str):
        query = text("SELECT * FROM sp_get_habits_last_7_days(:uid)")
        result = await self.db.execute(query, {"uid": firebase_uid})
        return result.mappings().all()

    async def get_habits_last_30_days(self, firebase_uid: str):
        query = text("SELECT * FROM sp_get_habits_last_30_days(:uid)")
        result = await self.db.execute(query, {"uid": firebase_uid})
        return result.mappings().all()

    async def get_weekly_insight(self, firebase_uid: str):
        query = text("SELECT * FROM sp_get_weekly_insight(:uid)")
        result = await self.db.execute(query, {"uid": firebase_uid})
        return result.mappings().first()
