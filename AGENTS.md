# AGENTS.md

Instrucciones para los agentes de IA (Claude Code, Codex, Copilot…) que trabajen en este repositorio.

## Proyecto

FitLife: app de entrenamiento, nutrición y progreso. Equipo VitalTech, 2.º DAM.

- `backend/`: API REST con FastAPI, SQLAlchemy 2, Alembic y PostgreSQL 16 en Docker Compose. Python 3.12.
- `frontend/`: app Flutter con Provider (todavía no existe).

Se desarrolla en Windows (PowerShell) y en Ubuntu (bash): todo tiene que funcionar en los dos.
Idioma: español en la interfaz, los comentarios, la documentación y los commits.

## Forma de trabajar

El desarrollador está aprendiendo. No escribas funcionalidades enteras por tu cuenta: explica, revisa y propone. Escribe código solo cuando te lo pida expresamente, y explica qué hace cada parte.

## Comandos (desde `backend/`, con el entorno virtual activado)

| Para | Windows (PowerShell) | Ubuntu (bash) |
|---|---|---|
| Activar el entorno | `.\.venv\Scripts\Activate.ps1` | `source .venv/bin/activate` |
| Base de datos | `docker compose up -d` | `docker compose up -d` |
| Servidor | `uvicorn app.main:app --reload --reload-dir app` | `uvicorn app.main:app --reload --reload-dir app` |
| Comprobar | `curl.exe http://localhost:8000/health` | `curl http://localhost:8000/health` |
| Migración nueva | `alembic revision --autogenerate -m "..."` | `alembic revision --autogenerate -m "..."` |
| Aplicar migraciones | `alembic upgrade head` | `alembic upgrade head` |

## Reglas

- No leas, muestres ni modifiques ningún `.env`. La plantilla es `backend/.env.example`.
- Ninguna contraseña, clave o URL de conexión en el código: todo sale de `app/config.py`.
- Rutas de archivos con `pathlib`, nunca con `\` ni `/` escritos a mano (el código corre en Windows y en Linux).
- No trabajes en `main`. Cada tarea en una rama `feature/…` o `fix/…`.
- Commits en Conventional Commits y en español: `feat: …`, `fix: …`, `chore: …`.
- Los cambios en las tablas, siempre con una migración de Alembic.
- Dependencias con versión fija (`==`) en `requirements.txt`.
- No hagas `git push` ni fusiones pull requests.
- Contraseñas solo con hash (`app/security.py`). Nunca se guardan ni se devuelven en claro: las respuestas usan los esquemas de `app/schemas.py`.
## Estilo

- Código en inglés (funciones, variables, clases, columnas). En español: los textos que ve el usuario, los comentarios y la documentación.
- Código limpio. Comenta solo el porqué, nunca lo obvio.
