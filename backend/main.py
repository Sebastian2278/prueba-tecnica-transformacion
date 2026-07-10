from fastapi import FastAPI, Depends, Response, Request
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from fastapi import HTTPException


from database import get_connection
from models import LoginRequest, AcuerdoCreate, EstadoUpdate
from auth import authenticate, create_token, require_scope

limiter = Limiter(key_func=get_remote_address)
app = FastAPI()
app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)

# Permite que el front (en otro puerto) llame a esta API con cookies
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5500", "http://127.0.0.1:5500"],  # ajusta al puerto de tu front
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/api/login")
@limiter.limit("5/minute")
def login(request: Request, data: LoginRequest, response: Response):
    user = authenticate(data.username, data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Usuario o contraseña incorrectos")
    token = create_token(data.username, user["scopes"])
    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,
        samesite="lax",
        max_age=8 * 3600
    )
    return {"message": "Login exitoso", "scopes": user["scopes"]}


@app.get("/api/acuerdos")
def listar_acuerdos(user=Depends(require_scope("read:acuerdos"))):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, titulo, descripcion, estado, fecha_creacion, creada_por FROM acuerdos ORDER BY fecha_creacion DESC")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return [
        {"id": r[0], "titulo": r[1], "descripcion": r[2], "estado": r[3], "fecha_creacion": str(r[4]), "creada_por": r[5]}
        for r in rows
    ]


@app.post("/api/acuerdos")
def crear_acuerdo(data: AcuerdoCreate, user=Depends(require_scope("write:acuerdos"))):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO acuerdos (titulo, descripcion, creada_por) VALUES (%s, %s, %s) RETURNING id",
        (data.titulo, data.descripcion, user["sub"])
    )
    new_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return {"message": "Acuerdo creado", "id": new_id}


@app.patch("/api/acuerdos/{acuerdo_id}/estado")
def actualizar_estado(acuerdo_id: str, data: EstadoUpdate, user=Depends(require_scope("write:acuerdos"))):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE acuerdos SET estado = %s WHERE id = %s", (data.estado, acuerdo_id))
    conn.commit()
    cur.close()
    conn.close()
    return {"message": "Estado actualizado"}