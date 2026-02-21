from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text

class CommunityRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_post(self, firebase_uid: str, content: str, category: str, image_url: str = None):
        query = text("SELECT * FROM sp_create_post(:uid, :content, :category, :image)")
        result = await self.db.execute(query, {
            "uid": firebase_uid,
            "content": content,
            "category": category,
            "image": image_url
        })
        await self.db.commit()
        return result.mappings().first()

    async def get_all_posts(self, firebase_uid: str):
        query = text("SELECT * FROM sp_get_all_posts(:uid)")
        result = await self.db.execute(query, {"uid": firebase_uid})
        return result.mappings().all()

    async def get_posts_by_category(self, category: str, firebase_uid: str):
        query = text("SELECT * FROM sp_get_posts_by_category(:category, :uid)")
        result = await self.db.execute(query, {
            "category": category,
            "uid": firebase_uid
        })
        return result.mappings().all()

    async def deactivate_post(self, firebase_uid: str, community_id: str):
        query = text("SELECT * FROM sp_deactivate_post(:uid, :post_id)")
        result = await self.db.execute(query, {
            "uid": firebase_uid,
            "post_id": community_id
        })
        await self.db.commit()
        return result.mappings().first()

    async def restore_post(self, firebase_uid: str, community_id: str):
        query = text("SELECT * FROM sp_restore_post(:uid, :post_id)")
        result = await self.db.execute(query, {
            "uid": firebase_uid,
            "post_id": community_id
        })
        await self.db.commit()
        return result.mappings().first()

    async def toggle_like(self, firebase_uid: str, community_id: str):
        query = text("SELECT * FROM sp_toggle_like(:uid, :post_id)")
        result = await self.db.execute(query, {
            "uid": firebase_uid,
            "post_id": community_id
        })
        await self.db.commit()
        return result.mappings().first()

    async def get_likes_count(self, community_id: str):
        query = text("SELECT * FROM sp_get_likes_count(:post_id)")
        result = await self.db.execute(query, {
            "post_id": community_id
        })
        return result.mappings().first()
