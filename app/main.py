from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from .config import settings
from .database.core import init_db
from app.routes.incidents import router as incident_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(title=settings.app_name,
    debug = settings.debug,
    docs_url='/docs',
    lifespan=lifespan)

app.add_middleware(CORSMiddleware, 
                   allow_origins=settings.cors_origins,
                   allow_credentials=True,
                   allow_methods=["*"],
                   allow_headers=["*"],                   
)

app.include_router(incident_router)

@app.get('/')
def root():
    return {
        'message': 'Welcome to fastapi shop API',
        "docs": "api/docs",
    }

@app.get('/health')
def health_check():
    return {'status': 'healthy'}