# README - Despliegue Flask + Nginx + Gunicorn en Arch Linux

Este proyecto implementa el despliegue de una aplicación Flask en un entorno de producción usando Nginx como proxy inverso y Gunicorn como servidor WSGI, específicamente adaptado para **Arch Linux**.

## 📁 Estructura del Proyecto

```
Despliegue flask linux gunicorn/
├── app.py                    # Aplicación Flask principal
├── wsgi.py                   # Punto de entrada WSGI para Gunicorn
├── requirements.txt          # Dependencias Python
├── miapp.service            # Archivo de servicio Systemd
├── miapp.conf               # Configuración de Nginx
├── INSTALACION.md           # Guía paso a paso de instalación
├── DIFERENCIAS.md           # Comparativa Arch vs Ubuntu/Debian
└── README.md                # Este archivo
```

## 🎯 Características de la Aplicación

- **Framework**: Flask 3.0.0
- **Servidor WSGI**: Gunicorn 21.2.0
- **Proxy inverso**: Nginx
- **Diseño moderno**: Interfaz web con glassmorphism y gradientes
- **Endpoints**:
  - `/` - Página principal con UI atractiva
  - `/health` - Health check para monitoreo
  - `/info` - Información de la aplicación

## 🚀 Inicio Rápido

### 1. Instalar dependencias del sistema

```bash
sudo pacman -Syu
sudo pacman -S python nginx python-pip
```

### 2. Crear usuario y preparar entorno

```bash
sudo useradd -m -s /bin/bash deploy
sudo usermod -a -G http deploy
```

### 3. Configurar el proyecto

Consulta el archivo **[INSTALACION.md](INSTALACION.md)** para instrucciones detalladas paso a paso.

## 📖 Documentación

### 📘 INSTALACION.md
Guía completa de instalación y despliegue con:
- Pasos detallados para configurar el sistema
- Configuración de Systemd y Nginx
- Troubleshooting y optimización
- Comandos de verificación

### 📙 DIFERENCIAS.md
Análisis comparativo entre Arch Linux y Ubuntu/Debian:
- Diferencias en gestión de paquetes
- Estructura de directorios
- Grupos y permisos
- Comandos y configuraciones

## 🔧 Componentes

### Flask (app.py)
Aplicación web con diseño moderno que incluye:
- Interfaz principal con efectos glassmorphism
- Gradientes CSS dinámicos
- Sistema de badges para tecnologías
- Responsive design

### Gunicorn (wsgi.py)
Servidor WSGI configurado con:
- 3 workers (ajustable según CPU)
- Comunicación via Unix socket
- Integración con Systemd

### Nginx (miapp.conf)
Proxy inverso con:
- Configuración optimizada para socket Unix
- Headers de seguridad
- Logging separado
- Soporte para archivos estáticos

### Systemd (miapp.service)
Servicio del sistema con:
- Auto-inicio en boot
- Restart automático en caso de fallo
- Usuario y grupo específicos de Arch Linux (http)

## ⚙️ Configuración Específica para Arch Linux

Este proyecto está **específicamente adaptado para Arch Linux**, con las siguientes particularidades:

✅ Uso del grupo `http` en lugar de `www-data`  
✅ Configuración de Nginx en `/etc/nginx/conf.d/` sin `sites-available/enabled`  
✅ Comando `python` en lugar de `python3`  
✅ Gestión de paquetes con `pacman`  
✅ Logs con `journalctl` para servicios systemd  

## 🔍 Verificación

Después de la instalación, verifica que todo funcione:

```bash
# Estado de servicios
sudo systemctl status miapp.service
sudo systemctl status nginx

# Prueba desde terminal
curl http://localhost/
curl http://localhost/health

# Logs
sudo journalctl -u miapp.service -f
sudo tail -f /var/log/nginx/miapp_access.log
```

## 🎨 Capturas de Pantalla

La aplicación presenta una interfaz moderna con:
- Diseño glassmorphism con efecto blur
- Gradiente púrpura degradado
- Animaciones hover en badges
- Iconos emoji para mejor UX
- Layout responsive

## 📊 Rendimiento

Configuración de workers de Gunicorn:
- **Por defecto**: 3 workers
- **Recomendado**: (2 x núcleos_CPU) + 1
- **Socket Unix**: Mejor rendimiento que HTTP

## 🔒 Seguridad

Para producción, considera implementar:
- HTTPS con Let's Encrypt
- Firewall (UFW)
- Headers de seguridad en Nginx
- Rate limiting
- Fail2ban

## 🛠️ Troubleshooting

### El servicio no inicia
```bash
sudo journalctl -u miapp.service -n 50
```

### Nginx muestra error 502
Verifica que el socket exista y tenga permisos correctos:
```bash
ls -la /home/deploy/miapp/miapp.sock
```

### Permisos denegados
Asegúrate de que el usuario `deploy` esté en el grupo `http`:
```bash
groups deploy
sudo usermod -a -G http deploy
```

## 📚 Recursos Adicionales

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Gunicorn Documentation](https://docs.gunicorn.org/)
- [Nginx Documentation](https://nginx.org/en/docs/)
- [Arch Wiki - Nginx](https://wiki.archlinux.org/title/Nginx)
- [Arch Wiki - Systemd](https://wiki.archlinux.org/title/Systemd)

## 👤 Autor

**Joel González Socas**

Proyecto realizado como actividad práctica de despliegue de aplicaciones Python en Arch Linux.

## 📝 Notas

Este proyecto es una implementación educativa que demuestra:
- Despliegue de aplicaciones Flask en producción
- Configuración de Nginx como proxy inverso
- Gestión de servicios con Systemd
- Adaptación de tutoriales Ubuntu/Debian a Arch Linux
- Buenas prácticas de seguridad y rendimiento

---

**¡Disfruta desplegando aplicaciones Flask en Arch Linux! 🚀**
