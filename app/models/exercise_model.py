from sqlalchemy import Column, Integer, String
from app.core.database import Base

# Modelo que representa la tabla "exercises" en la base de datos
class Exercise(Base):
    __tablename__ = "exercises"  # Nombre de la tabla

    # ID único del ejercicio (clave primaria)
    id = Column(Integer, primary_key=True, index=True)

    # Nombre del ejercicio (ej: "Sentadilla", "Press banca")
    nombre = Column(String, nullable=False)

    # Grupo muscular principal que trabaja el ejercicio (ej: "Piernas", "Espalda")
    grupo_muscular = Column(String, nullable=False)

    # Equipo necesario para realizarlo (ej: "Mancuernas", "Barra") — puede ser opcional
    equipo_necesario = Column(String, nullable=True)

    # Repeticiones sugeridas para este ejercicio (opcional)
    repeticiones_sugeridas = Column(Integer, nullable=True)

    # Series sugeridas recomendadas para este ejercicio (opcional)
    series_sugeridas = Column(Integer, nullable=True)
