from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text

class UserRepository:
    def __init__(self, db: AsyncSession):
        self.db = db
        
    async def get_profile_by_uid(self, firebase_uid: str):
        query = text("SELECT * FROM sp_get_profile_by_uid(:uid)")
        result = await self.db.execute(query, {"uid": firebase_uid})
        return result.mappings().first()
        
    async def update_profile(self, firebase_uid: str, name: str = None, email: str = None):
        # We need the current profile to keep previous data if not provided (CP-04)
        current = await self.get_profile_by_uid(firebase_uid)
        if not current:
            return None
            
        final_name = name if name is not None else current["prof_name"]
        final_email = email if email is not None else current.get("prof_email")

        query = text("SELECT * FROM sp_update_profile(:uid, :name, :email)")
        result = await self.db.execute(query, {
            "uid": firebase_uid,
            "name": final_name,
            "email": final_email
        })
        await self.db.commit()
        return result.mappings().first()
