from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from iaopenfinance.app.routes.auth import router as auth_router

app = FastAPI(title="IA OpenFinance")

app.mount("/static", StaticFiles(directory="app/static"), name="static")
app.include_router(auth_router)
