from pydantic import BaseModel
from typing import Optional

class LoginRequest(BaseModel):
    username: str
    password: str

class AcuerdoCreate(BaseModel):
    titulo: str
    descripcion: Optional[str] = None

class EstadoUpdate(BaseModel):
    estado: str