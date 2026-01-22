"""
Punto de entrada WSGI para Gunicorn
Este archivo es llamado por Gunicorn para iniciar la aplicación Flask
"""
from app import app

if __name__ == "__main__":
    app.run()
