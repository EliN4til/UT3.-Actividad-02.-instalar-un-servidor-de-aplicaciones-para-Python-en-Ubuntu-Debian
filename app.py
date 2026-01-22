"""
Aplicación Flask de ejemplo para despliegue con Nginx y Gunicorn en Arch Linux
"""
from flask import Flask, render_template_string

app = Flask(__name__)

# Template HTML simple embebido
HOME_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mi Aplicación Flask</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #fff;
        }
        .container {
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            padding: 60px 80px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
            border: 1px solid rgba(255, 255, 255, 0.2);
            text-align: center;
            max-width: 600px;
        }
        h1 {
            font-size: 3em;
            margin-bottom: 20px;
            text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
        }
        .info {
            background: rgba(255, 255, 255, 0.2);
            padding: 20px;
            border-radius: 10px;
            margin-top: 30px;
        }
        .info p {
            margin: 10px 0;
            font-size: 1.1em;
        }
        .badge {
            display: inline-block;
            background: rgba(255, 255, 255, 0.3);
            padding: 8px 16px;
            border-radius: 20px;
            margin: 5px;
            font-weight: bold;
        }
        .emoji {
            font-size: 60px;
            margin-bottom: 20px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="emoji">🚀</div>
        <h1>¡Aplicación Desplegada!</h1>
        <p style="font-size: 1.2em; margin: 20px 0;">
            Flask + Gunicorn + Nginx en Arch Linux
        </p>
        <div class="info">
            <p><strong>Estado:</strong> ✅ Funcionando correctamente</p>
            <p><strong>Servidor:</strong> Gunicorn (WSGI)</p>
            <p><strong>Proxy:</strong> Nginx</p>
            <p><strong>Sistema:</strong> Arch Linux</p>
        </div>
        <div style="margin-top: 30px;">
            <span class="badge">Python</span>
            <span class="badge">Flask</span>
            <span class="badge">Gunicorn</span>
            <span class="badge">Nginx</span>
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    """Ruta principal de la aplicación"""
    return render_template_string(HOME_TEMPLATE)

@app.route('/health')
def health():
    """Endpoint de health check para monitoreo"""
    return {'status': 'healthy', 'service': 'flask-app'}, 200

@app.route('/info')
def info():
    """Información sobre la aplicación"""
    return {
        'app': 'Flask Application',
        'version': '1.0.0',
        'server': 'Gunicorn',
        'proxy': 'Nginx',
        'os': 'Arch Linux'
    }

if __name__ == '__main__':
    # Solo para desarrollo local
    # En producción, Gunicorn usará el módulo wsgi
    app.run(debug=True, host='0.0.0.0', port=5000)
