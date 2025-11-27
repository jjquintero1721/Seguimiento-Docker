from pydantic_settings import BaseSettings

# Clase para cargar configuraciones desde variables de entorno
class Settings(BaseSettings):
    # URL de conexión a la base de datos (se obtiene desde .env o el entorno del sistema)
    DATABASE_URL: str

    class Config:
        # Archivo donde se buscarán variables de entorno por defecto
        env_file = ".env"

# Instancia global usada en toda la aplicación para acceder a la configuración
settings = Settings()
