from fastapi import FastAPI
from routes.note import router
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# Include router
app.include_router(router)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")