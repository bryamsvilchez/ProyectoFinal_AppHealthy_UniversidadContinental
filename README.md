# Habits+ Backend 🍃💧💤🏃

Este es el backend oficial del proyecto **Habits+ : Seguimiento Inteligente de Bienestar** (ODS 3). Desarrollado con **FastAPI**, **PostgreSQL** y protegido con autenticación de **Firebase**.

## Requisitos

- Python 3.10+
- PostgreSQL
- Cuenta de Firebase activa (Proyecto con Authentication habilitado)

## 💻 Instalación Local

1. **Clonar proyecto e instalar dependencias:**
   ```bash
   # (Recomendable crear un entorno virtual previamente)
   python -m venv .venv
   source .venv/bin/activate  # En Mac/Linux
   # .venv\Scripts\activate   # En Windows
   
   pip install -r requirements.txt
   ```

2. **Configurar base de datos:**
   Se asume que la base de datos PostgreSQL ya contiene las tablas `tblProfiles`, `tblGoals`, `tblDaily_Habits`, `tblCommunity_Posts` y `tblPost_Likes`, además de los procedimientos almacenados (SP) listados en la documentación.

3. **Variables de Entorno (`.env`):**
   Duplica el archivo `.env.example` y renómbralo a `.env`:
   ```bash
   cp .env.example .env
   ```
   Rellénalo con los datos reales:
   ```env
   ENVIRONMENT=local
   DATABASE_URL=postgresql+asyncpg://USUARIO:PASSWORD@HOST/BASE_DE_DATOS
   FIREBASE_CREDENTIALS_PATH=./firebase-credentials.json
   ```

4. **Credenciales de Firebase:**
   Descarga el archivo JSON con la clave privada de la cuenta de servicio de Firebase y colócalo en la raíz del backend con el nombre `firebase-credentials.json`.

5. **Levantar el servicio:**
   ```bash
   uvicorn src.main:app --reload
   ```
   La API estará en vivo en `http://localhost:8000`.
   Accede a Swagger UI (Documentación interactiva) en `http://localhost:8000/docs`.


## 🚀 Despliegue en Render

El repositorio cuenta con un archivo `render.yaml` preparado para un **Web Service**. La BD existente `"healthy-app"` de Render se conectará directamente si está en la misma cuenta.

1. **Crear el Web Service** en Render conectando este repositorio.
2. Render automáticamente leerá el `render.yaml` y preconfigurará:
   - Tipo de servicio y Build Command (`pip install -r requirements.txt`)
   - Start Command (`uvicorn src.main:app --host 0.0.0.0 --port $PORT`)
   - Enlace automático de la base de datos `healthy-app` a la variable de entorno `DATABASE_URL`.
3. **Configurar Archivos Secretos (Secret Files) en Render:**
   En la pestaña "Environment" del servicio web en Render, añade un **Secret File**:
   - **Filename**: `firebase-credentials.json`
   - **Content**: Pega aquí todo el contenido del JSON de Firebase.
4. Render desplegará el servicio en unos minutos.

## Uso Básico
- Cada endpoint requiere agregar el encabezado `"Authorization": "Bearer <Firebase-ID-Token>"` para autenticar.
- Flutter debe obtener el token luego del login y pasárselo al backend en todas las peticiones (salvo `/`).
