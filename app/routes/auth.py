from pathlib import Path

from fastapi import APIRouter
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel

router = APIRouter()

class LoginRequest(BaseModel):
    username: str
    password: str

@router.get("/", response_class=HTMLResponse)
async def login_page():
    html_path = Path("app/templates") / "login.html"
    return HTMLResponse(html_path.read_text(encoding="utf-8"))

@router.post("/api/login")
async def api_login(data: LoginRequest):
    if data.username == "admin" and data.password == "admin":
        return {"success": True, "message": "Login realizado com sucesso!"}
    return JSONResponse({"success": False, "message": "Usuário ou senha inválidos"}, status_code=401)
