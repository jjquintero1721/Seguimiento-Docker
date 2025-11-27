from sqlalchemy.orm import Session
from app.models.exercise_model import Exercise
from app.schemas.exercise_schema import ExerciseCreate

# Capa encargada de interactuar directamente con la base de datos
class ExerciseRepository:

    # Obtener todos los ejercicios
    def get_all(self, db: Session):
        return db.query(Exercise).all()

    # Obtener un ejercicio por ID
    def get_by_id(self, db: Session, exercise_id: int):
        return db.query(Exercise).filter(Exercise.id == exercise_id).first()

    # Crear un nuevo ejercicio
    def create(self, db: Session, data: ExerciseCreate):
        # Crear instancia del modelo usando los datos del schema
        new_exercise = Exercise(**data.dict())
        db.add(new_exercise)
        db.commit()          # Guarda cambios en la BD
        db.refresh(new_exercise)  # Actualiza la instancia con los datos finales
        return new_exercise

    # Actualizar un ejercicio existente
    def update(self, db: Session, exercise_id: int, data: ExerciseCreate):
        exercise = self.get_by_id(db, exercise_id)
        if not exercise:
            return None  # Si no existe, devolver None

        # Actualiza cada campo recibido en la petición
        for key, value in data.dict().items():
            setattr(exercise, key, value)

        db.commit()
        db.refresh(exercise)
        return exercise

    # Eliminar un ejercicio por ID
    def delete(self, db: Session, exercise_id: int):
        exercise = self.get_by_id(db, exercise_id)
        if not exercise:
            return None  # No existe, no se elimina nada

        db.delete(exercise)
        db.commit()
        return True  # Indica eliminación exitosa
