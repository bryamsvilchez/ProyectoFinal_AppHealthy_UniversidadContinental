from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from firebase_admin import auth
from src.core.database import get_db

security = HTTPBearer()

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
) -> dict:
    token = credentials.credentials
    try:
        decoded_token = auth.verify_id_token(token)
        uid = decoded_token.get("uid")
        
        if not uid:
            raise ValueError("Token does not contain uid")

        email = decoded_token.get("email")
        name = decoded_token.get("name") or "Usuario"

        # Find or create user profile using stored procedure
        query = text("SELECT * FROM sp_create_or_get_profile(:uid, :name, :email)")
        result = await db.execute(query, {"uid": uid, "name": name, "email": email})
        profile = result.mappings().first()
        
        # sp_create_or_get_profile returns a record matching tblProfiles structure
        if not profile:
            raise ValueError("Could not create or get profile")
            
        await db.commit() # The sp_create_or_get_profile might insert, so commit is safe/necessary.
        return dict(profile)
        
    except auth.InvalidIdTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid Firebase ID token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    except auth.ExpiredIdTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Expired Firebase ID token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Authentication error: {str(e)}",
            headers={"WWW-Authenticate": "Bearer"},
        )
