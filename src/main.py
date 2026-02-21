from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.core.firebase import init_firebase
from src.core.database import engine

from src.apis.routes.users import router as users_router
from src.apis.routes.goals import router as goals_router
from src.apis.routes.habits import router as habits_router
from src.apis.routes.community import router as community_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize Firebase on startup
    init_firebase()
    yield
    
app = FastAPI(
    title="Habits+ API",
    description="Backend for Habits+: Seguimiento Inteligente de Bienestar",
    version="0.1.0",
    lifespan=lifespan
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(users_router)
app.include_router(goals_router)
app.include_router(habits_router)
app.include_router(community_router)

@app.get("/", tags=["Health"])
def read_root():
    return {"message": "Welcome to Habits+ API"}
