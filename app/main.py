from fastapi import FastAPI
from app.api.exercise_router import router as exercise_router
from app.core.database import Base, engine

# Crea la aplicación FastAPI
app = FastAPI(title="Gym Exercise API")

# Crea automáticamente las tablas en la base de datos (si no existen)
Base.metadata.create_all(bind=engine)

# Registra las rutas del módulo de ejercicios en la app principal
app.include_router(exercise_router)
