from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.schemas.exercise_schema import ExerciseCreate, ExerciseResponse
from app.repositories.exercise_repository import ExerciseRepository
from app.services.exercise_service import ExerciseService

# Mensaje estándar para cuando un ejercicio no existe
MSG_EXERCISE_NOT_FOUND = "Exercise not found"

# Router principal para el módulo de ejercicios
router = APIRouter(prefix="/exercises", tags=["Exercises"])


# Dependencia que crea y cierra la sesión con la base de datos
def get_db():
    db = SessionLocal()
    try:
        yield db  # Se entrega la conexión a quien la necesite
    finally:
        db.close()  # Siempre se cierra después de usarla


# Instancia del servicio que manejará la lógica del negocio
service = ExerciseService(ExerciseRepository())


# ======= RUTAS =======

@router.get("/", response_model=list[ExerciseResponse])
def list_exercises(db: Session = Depends(get_db)):
    """
    Obtiene la lista de todos los ejercicios.
    """
    return service.list_exercises(db)


@router.get("/{exercise_id}", response_model=ExerciseResponse)
def get_exercise(exercise_id: int, db: Session = Depends(get_db)):
    """
    Obtiene un ejercicio por su ID.
    """
    exercise = service.get_exercise(db, exercise_id)
    if not exercise:
        # Si no existe, devuelve error 404
        raise HTTPException(status_code=404, detail=MSG_EXERCISE_NOT_FOUND)
    return exercise


@router.post("/", response_model=ExerciseResponse)
def create_exercise(data: ExerciseCreate, db: Session = Depends(get_db)):
    """
    Crea un nuevo ejercicio en la base de datos.
    """
    return service.create_exercise(db, data)


@router.put("/{exercise_id}", response_model=ExerciseResponse)
def update_exercise(exercise_id: int, data: ExerciseCreate, db: Session = Depends(get_db)):
    """
    Actualiza un ejercicio existente por su ID.
    """
    updated = service.update_exercise(db, exercise_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail=MSG_EXERCISE_NOT_FOUND)
    return updated


@router.delete("/{exercise_id}")
def delete_exercise(exercise_id: int, db: Session = Depends(get_db)):
    """
    Elimina un ejercicio de la base de datos por su ID.
    """
    deleted = service.delete_exercise(db, exercise_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Exercise not found")

    return {"message": "Exercise deleted successfully"}
