from pydantic import BaseModel

# Schema base con los campos comunes para crear y devolver ejercicios
class ExerciseBase(BaseModel):
    nombre: str                      # Nombre del ejercicio
    grupo_muscular: str              # Grupo muscular objetivo
    equipo_necesario: str | None = None     # Equipo requerido (opcional)
    repeticiones_sugeridas: int | None = None  # Repeticiones recomendadas (opcional)
    series_sugeridas: int | None = None        # Series recomendadas (opcional)

# Schema usado para crear ejercicios (hereda todos los campos de ExerciseBase)
class ExerciseCreate(ExerciseBase):
    pass

# Schema usado para devolver ejercicios al cliente
class ExerciseResponse(ExerciseBase):
    id: int   # ID del ejercicio en la BD

    class Config:
        orm_mode = True  # Permite convertir modelos ORM a este schema automáticamente
