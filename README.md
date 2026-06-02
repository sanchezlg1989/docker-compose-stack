# 🐳 Docker Compose Stack — Flask + Nginx + PostgreSQL

Stack de producción containerizado con Flask, Nginx como reverse proxy y PostgreSQL. Incluye pipeline CI/CD con GitHub Actions.

![CI/CD](https://github.com/sanchezlg1989/docker-compose-stack/actions/workflows/ci-cd.yml/badge.svg)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Nginx](https://img.shields.io/badge/Nginx-1.25-009639?logo=nginx&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql&logoColor=white)

---

## 📐 Arquitectura

```
Internet
   │
   ▼
┌──────────────┐
│    Nginx     │  :80  ← Reverse proxy, maneja requests HTTP
│  (frontend)  │
└──────┬───────┘
       │ proxy_pass
       ▼
┌──────────────┐
│  Flask App   │  :5000  ← API REST con Gunicorn
│  (backend)   │
└──────┬───────┘
       │ psycopg2
       ▼
┌──────────────┐
│  PostgreSQL  │  :5432  ← Base de datos (solo red interna)
│  (database)  │
└──────────────┘
```

**Redes Docker:**
- `frontend`: Nginx ↔ Flask
- `backend`: Flask ↔ PostgreSQL (aislada, sin exposición al exterior)

---

## 🚀 Levantar el stack

### Prerequisitos
- Docker Engine 24+
- Docker Compose v2+

### Pasos

```bash
# 1. Clonar el repositorio
git clone https://github.com/sanchezlg1989/docker-compose-stack.git
cd docker-compose-stack

# 2. Configurar variables de entorno
cp .env.example .env
# Editar .env con tus valores

# 3. Levantar todos los servicios
docker compose up -d --build

# 4. Verificar que todo esté corriendo
docker compose ps
```

---

## 🔗 Endpoints disponibles

| Endpoint | Descripción |
|----------|-------------|
| `GET /` | Info del servicio |
| `GET /health` | Health check (app + DB) |
| `GET /visits` | Registra y cuenta visitas |
| `GET /nginx-health` | Health check de Nginx |

```bash
# Probar endpoints
curl http://localhost/
curl http://localhost/health
curl http://localhost/visits
```

---

## ⚙️ CI/CD con GitHub Actions

El pipeline se activa en cada push a `main` o `develop`:

```
push → [Test & Lint] → [Build & Push Image] → [Compose Validation]
                                                      ├── docker compose up
                                                      ├── curl /health
                                                      └── docker compose down
```

**Jobs:**
1. **Test & Lint** — flake8 + pytest
2. **Build & Push** — imagen publicada en GitHub Container Registry (GHCR)
3. **Compose Validation** — levanta el stack completo y verifica health checks

---

## 📁 Estructura del proyecto

```
docker-compose-stack/
├── .github/
│   └── workflows/
│       └── ci-cd.yml          # Pipeline CI/CD
├── app/
│   ├── app.py                 # Aplicación Flask
│   ├── requirements.txt       # Dependencias Python
│   └── Dockerfile             # Multi-stage build
├── db/
│   └── init.sql               # Schema inicial de PostgreSQL
├── nginx/
│   └── nginx.conf             # Configuración reverse proxy
├── docker-compose.yml         # Orquestación de servicios
├── .env.example               # Variables de entorno de ejemplo
└── .gitignore
```

---

## 🛠️ Comandos útiles

```bash
# Ver logs de todos los servicios
docker compose logs -f

# Ver logs de un servicio específico
docker compose logs -f app

# Reiniciar un servicio sin bajar el stack
docker compose restart app

# Conectarse a la base de datos
docker compose exec db psql -U appuser -d appdb

# Bajar el stack y eliminar volúmenes
docker compose down -v
```

---

## 🔒 Buenas prácticas implementadas

- ✅ **Multi-stage build** en Dockerfile (imagen más liviana)
- ✅ **Usuario no-root** en el contenedor de la app
- ✅ **Health checks** en todos los servicios
- ✅ **depends_on con condición** (espera health checks reales)
- ✅ **Redes separadas** frontend/backend
- ✅ **Secrets via variables de entorno** (nunca hardcodeados)
- ✅ **Volúmenes nombrados** para persistencia de datos
- ✅ **restart: unless-stopped** para resiliencia

---

## 📬 Contacto

Lucas Sanchez — [LinkedIn](https://linkedin.com/in/tu-perfil) — Rosario, Argentina
