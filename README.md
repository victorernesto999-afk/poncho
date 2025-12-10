# Sistema de Gestión Escolar

Esta es una aplicación web simple para gestionar estudiantes, materias e inscripciones.

## Tecnologías
- Python 3.9
- Flask
- PostgreSQL
- Docker & Docker Compose

## Cómo Ejecutar

### Opción 1: Docker (Recomendado)
```bash
docker-compose up --build
```
La aplicación estará disponible en [http://localhost:8000](http://localhost:8000).

### Opción 2: Localmente
Requiere Python y un servidor PostgreSQL corriendo.

1.  Crear entorno virtual: `python -m venv venv`
2.  Activar: `.\venv\Scripts\activate` (Windows)
3.  Instalar dependencias: `pip install -r requirements.txt`
4.  Configurar `.env` con sus credenciales de base de datos.
5.  Ejecutar: `python run.py`

## Uso
1.  Vaya a la página principal.
2.  Use el endpoint `/seed` (o el enlace en la UI) para poblar la base de datos con datos de prueba.
3.  Use el formulario de inscripción para registrar estudiantes en materias.
