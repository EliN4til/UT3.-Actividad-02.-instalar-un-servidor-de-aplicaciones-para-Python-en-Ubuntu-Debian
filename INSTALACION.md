# Guía de Despliegue - Flask con Nginx y Gunicorn en Arch Linux

## 📋 Requisitos Previos

- Sistema Arch Linux actualizado
- Acceso root o sudo
- Python 3.x instalado

## 🚀 Pasos de Instalación

### Paso 1: Actualizar el Sistema e Instalar Dependencias

```bash
# Actualizar el sistema
sudo pacman -Syu

# Instalar paquetes necesarios
sudo pacman -S python nginx python-pip
```

### Paso 2: Crear Usuario para la Aplicación

```bash
# Crear usuario 'deploy' sin privilegios
sudo useradd -m -s /bin/bash deploy

# Añadir el usuario al grupo 'http' (grupo de Nginx en Arch Linux)
sudo usermod -a -G http deploy
```

### Paso 3: Preparar el Directorio del Proyecto

```bash
# Cambiar al usuario deploy
sudo su - deploy

# Crear directorio para la aplicación
mkdir -p /home/deploy/miapp
cd /home/deploy/miapp

# Crear entorno virtual
python -m venv venv

# Activar el entorno virtual
source venv/bin/activate
```

### Paso 4: Copiar Archivos del Proyecto

Copia los siguientes archivos al directorio `/home/deploy/miapp`:
- `app.py`
- `wsgi.py`
- `requirements.txt`

```bash
# Desde el directorio del usuario deploy
cd /home/deploy/miapp

# Instalar dependencias
source venv/bin/activate
pip install -r requirements.txt
```

### Paso 5: Verificar la Aplicación Flask

```bash
# Probar la aplicación localmente
python app.py

# La aplicación debería estar corriendo en http://localhost:5000
# Presiona Ctrl+C para detenerla
```

### Paso 6: Configurar el Servicio Systemd

```bash
# Volver al usuario con privilegios
exit  # salir del usuario deploy

# Copiar el archivo de servicio
sudo cp miapp.service /etc/systemd/system/

# Recargar systemd para reconocer el nuevo servicio
sudo systemctl daemon-reload

# Habilitar el servicio para que inicie al arrancar
sudo systemctl enable miapp.service

# Iniciar el servicio
sudo systemctl start miapp.service

# Verificar el estado
sudo systemctl status miapp.service
```

### Paso 7: Verificar el Socket de Gunicorn

```bash
# El socket debe existir y tener los permisos correctos
ls -la /home/deploy/miapp/miapp.sock

# Debería mostrar algo como:
# srwxrwx--- 1 deploy http 0 ... miapp.sock
```

### Paso 8: Configurar Nginx

```bash
# Crear el directorio conf.d si no existe
sudo mkdir -p /etc/nginx/conf.d

# Copiar la configuración de Nginx
sudo cp miapp.conf /etc/nginx/conf.d/

# Verificar que nginx.conf incluya archivos de conf.d
# Editar /etc/nginx/nginx.conf y asegurarse de que contenga:
# include /etc/nginx/conf.d/*.conf;
```

### Paso 9: Crear archivo proxy_params (si no existe)

```bash
# Crear el archivo proxy_params
sudo tee /etc/nginx/proxy_params > /dev/null <<EOF
proxy_set_header Host \$host;
proxy_set_header X-Real-IP \$remote_addr;
proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
proxy_set_header X-Forwarded-Proto \$scheme;
EOF
```

### Paso 10: Verificar y Reiniciar Nginx

```bash
# Verificar la configuración de Nginx
sudo nginx -t

# Si la configuración es correcta, habilitar y reiniciar Nginx
sudo systemctl enable nginx
sudo systemctl restart nginx

# Verificar el estado
sudo systemctl status nginx
```

## ✅ Verificación del Despliegue

### Verificar que los servicios estén corriendo

```bash
# Estado de Gunicorn
sudo systemctl status miapp.service

# Estado de Nginx
sudo systemctl status nginx
```

### Probar la aplicación

```bash
# Desde la línea de comandos
curl http://localhost/

# También puedes acceder desde el navegador:
# http://localhost/
# http://tu-ip-del-servidor/
```

### Endpoints disponibles

1. **Página principal**: `http://localhost/`
2. **Health check**: `http://localhost/health`
3. **Información**: `http://localhost/info`

## 🔧 Troubleshooting

### Ver logs de Gunicorn

```bash
sudo journalctl -u miapp.service -f
```

### Ver logs de Nginx

```bash
# Access log
sudo tail -f /var/log/nginx/miapp_access.log

# Error log
sudo tail -f /var/log/nginx/miapp_error.log
```

### Reiniciar servicios

```bash
# Reiniciar Gunicorn
sudo systemctl restart miapp.service

# Reiniciar Nginx
sudo systemctl restart nginx
```

### Permisos del socket

Si hay problemas de permisos:

```bash
# Verificar que el usuario deploy esté en el grupo http
groups deploy

# Verificar permisos del directorio
ls -la /home/deploy/miapp/
```

## 📊 Optimización

### Ajustar número de workers de Gunicorn

Edita `/etc/systemd/system/miapp.service` y cambia el número de workers:

```
--workers 3  # Recomendado: (2 x núcleos_CPU) + 1
```

Luego:

```bash
sudo systemctl daemon-reload
sudo systemctl restart miapp.service
```

## 🔒 Seguridad (Producción)

Para un entorno de producción, considera:

1. **Usar HTTPS con Let's Encrypt**:
```bash
sudo pacman -S certbot certbot-nginx
sudo certbot --nginx -d tu-dominio.com
```

2. **Configurar firewall**:
```bash
sudo pacman -S ufw
sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable
```

3. **Hardening de Nginx**: Añadir headers de seguridad en la configuración

## 🎯 Diferencias clave con Ubuntu/Debian

| Aspecto | Ubuntu/Debian | Arch Linux |
|---------|---------------|------------|
| Gestor de paquetes | `apt` | `pacman` |
| Grupo web | `www-data` | `http` |
| Config Nginx | `sites-available/enabled` | `conf.d/` directamente |
| Python | `python3` explícito | `python` (alias directo) |
| Estructura | Más directorios auxiliares | Estructura simplificada |

## 📝 Comandos Útiles

```bash
# Ver todos los servicios activos
systemctl list-units --type=service --state=running

# Ver puertos en escucha
sudo ss -tlnp | grep -E '(nginx|gunicorn)'

# Recargar configuración de Nginx sin downtime
sudo nginx -s reload
```

---

**✨ ¡Despliegue completado exitosamente!** Tu aplicación Flask debería estar corriendo y accesible a través de Nginx.
