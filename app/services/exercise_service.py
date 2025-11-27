from sqlalchemy.orm import Session
from app.repositories.exercise_repository import ExerciseRepository
from app.schemas.exercise_schema import ExerciseCreate

# Capa de lógica del negocio para los ejercicios
class ExerciseService:
    def __init__(self, repository: ExerciseRepository):
        # Se recibe el repositorio encargado de acceder a la BD
        self.repository = repository

    # Obtener todos los ejercicios
    def list_exercises(self, db: Session):
        return self.repository.get_all(db)

    # Obtener un ejercicio por ID
    def get_exercise(self, db: Session, exercise_id: int):
        return self.repository.get_by_id(db, exercise_id)

    # Crear un nuevo ejercicio
    def create_exercise(self, db: Session, data: ExerciseCreate):
        return self.repository.create(db, data)

    # Actualizar ejercicio existente
    def update_exercise(self, db: Session, exercise_id: int, data: ExerciseCreate):
        return self.repository.update(db, exercise_id, data)

    # Eliminar ejercicio por ID
    def delete_exercise(self, db: Session, exercise_id: int):
        return self.repository.delete(db, exercise_id)
