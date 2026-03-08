from fastapi import FastAPI

from app.config import settings
from app.db import Base, engine
from app.routers.files import router as files_router
from app.routers.people import router as people_router
from app.routers.root import router as root_router
from app.routers.users import router as users_router

app = FastAPI(title=settings.app_name)


@app.on_event("startup")
def startup() -> None:
    Base.metadata.create_all(bind=engine)


app.include_router(root_router)
app.include_router(users_router)
app.include_router(files_router)
app.include_router(people_router)

