# Prueba Técnica - Analista II Transformación de Procesos

## Descripción
API REST + frontend para gestión de acuerdos, con autenticación por JWT y control de acceso por scopes (read:acuerdos, write:acuerdos).

## Tecnologías
- Base de datos: PostgreSQL
- Backend: Python 3.9 + FastAPI
- Frontend: HTML, CSS, JavaScript (vanilla)

## Estructura del proyecto
database/   -> script SQL
backend/    -> API REST (FastAPI)
frontend/   -> interfaz web

## Cómo correr el proyecto

### 1. Base de datos
1. Crear base de datos: `createdb prueba_tecnica`
2. Ejecutar script: `psql -U postgres -d prueba_tecnica -f database/schema.sql`

### 2. Backend
1. `cd backend`
2. `python -m venv venv`
3. Activar entorno: `venv\Scripts\activate` (Windows)
4. `pip install -r requirements.txt`
5. Copiar `.env.example` a `.env` y llenar con tus credenciales reales
6. `uvicorn main:app --reload`
7. Documentación interactiva en: http://127.0.0.1:8000/docs

### 3. Frontend
1. Abrir `frontend/login.html` con Live Server (extensión de VS Code)
2. Usuarios de prueba:
   - admin / admin (lectura y escritura)
   - cliente / cliente (solo lectura)

## Deudas técnicas
- Las contraseñas están hardcodeadas en variables de entorno en texto plano, en un entorno real deberían estar hasheadas (bcrypt) y en una tabla de usuarios en base de datos.
- No hay refresh token, el JWT expira a las 8 horas y obliga a loguearse de nuevo.
- El CORS está configurado para un origen fijo (localhost:5500), en producción debe ajustarse al dominio real.
- Falta manejo de errores más granular en el frontend (por ahora solo se muestra un mensaje genérico).
- No hay tests automatizados (unitarios/integración).