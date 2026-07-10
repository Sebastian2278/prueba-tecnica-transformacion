import os
import jwt
from datetime import datetime, timedelta
from fastapi import HTTPException, Request
from dotenv import load_dotenv
load_dotenv()

JWT_SECRET = os.getenv("JWT_SECRET")
ALGORITHM = "HS256"

USERS = {os.getenv("ADMIN_USER"): {
        "password": os.getenv("ADMIN_PASS"),
        "scopes": ["read:acuerdos", "write:acuerdos"]
    },
    os.getenv("CLIENTE_USER"): {
        "password": os.getenv("CLIENTE_PASS"),
        "scopes": ["read:acuerdos"]
    }
}

def authenticate(username: str, password: str):
    user = USERS.get(username)
    if not user or user["password"] != password:
        return None
    return user

def create_token(username: str, scopes: list):
    payload = {
        "sub": username,
        "scopes": scopes,
        "exp": datetime.utcnow() + timedelta(hours=8)
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=ALGORITHM)

def get_current_user(request: Request):
    token = request.cookies.get("access_token")
    if not token:
        raise HTTPException(status_code=401, detail="No autenticado")
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[ALGORITHM])
        return payload
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Token inválido o expirado")

def require_scope(scope: str):
    def checker(request: Request):
        user = get_current_user(request)
        if scope not in user.get("scopes", []):
            raise HTTPException(status_code=403, detail="Sin permisos suficientes")
        return user
    return checker