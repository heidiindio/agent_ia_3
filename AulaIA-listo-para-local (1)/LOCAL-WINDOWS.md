# Ejecutar AulaIA en tu laptop (Windows) y completar la práctica

Todos los comandos se ejecutan en PowerShell, dentro de la carpeta `agente-ia/`.

## 0. Requisitos
- Python 3.11 o superior (python.org, marca "Add python.exe to PATH").
- Git y una cuenta de GitHub (para el despliegue).
- Cuentas gratuitas: Supabase, Google AI Studio y Vercel.

## 1. Crear TUS servicios (10 min)
1. **Supabase** → New project. Guarda la contraseña de la base de datos.
   - SQL Editor → pega todo `schema.sql` → Run.
   - Authentication → Providers → Email: para probar en local **desactiva "Confirm email"** (evita el límite de correos y los enlaces de confirmación). Actívalo de nuevo solo si lo necesitas.
   - Project Settings → API: copia **Project URL** y la clave **anon public**.
   - Connect (o Project Settings → Database) → Connection string → **Session pooler** (URI). Copia la cadena y deja `[YOUR-PASSWORD]` tal cual: el código lo reemplaza con el valor de `DB_PASSWORD`.
2. **Google AI Studio** → Get API key → crea una clave.

## 2. Instalar y configurar
```powershell
.\setup_local.ps1
notepad .env
```
Rellena `.env` (sin comillas ni espacios):
```
GOOGLE_API_KEY=tu_clave_de_gemini
DATABASE_URL=postgresql://postgres.xxxx:[YOUR-PASSWORD]@aws-0-region.pooler.supabase.com:5432/postgres
DB_PASSWORD=la_contraseña_de_tu_base
SUPABASE_URL=https://xxxx.supabase.co
SUPABASE_ANON_KEY=tu_clave_anon
GEMINI_MODEL=gemini-3.5-flash-lite
```
Si PowerShell bloquea el script: `Set-ExecutionPolicy -Scope Process Bypass` y vuelve a ejecutarlo.

## 3. Verificar y cargar documentos
```powershell
.\.venv\Scripts\python.exe check_env.py      # todo debe salir [OK]
.\.venv\Scripts\python.exe ingest.py         # carga knowledge/ en pgvector
.\.venv\Scripts\python.exe check_env.py      # ahora debe mostrar fragmentos > 0
```
`check_env.py` te dice exactamente qué falla (variables, base de datos, extensión vector, Auth, Gemini chat, embeddings).

## 4. Ejecutar
```powershell
.\run_local.ps1
```
Se abre http://localhost:8000. Crea una cuenta y prueba:
- «¿Qué es RAG y por qué no garantiza respuestas correctas?» → debe mostrar `Fuentes: guia-ia-generativa.md`.
- «¿Qué temperatura hay ahora en Manta?» → usa Open-Meteo.
- Recarga la página, abre la conversación y pregunta «¿Qué pregunté antes?».
- Segundo usuario: abre una ventana de incógnito y crea otra cuenta; no debe ver las conversaciones del primero.

## 5. Hacerlo tuyo (la práctica es individual)
- Cambia o agrega documentos propios en `knowledge/` (md, txt o pdf) y ejecuta `ingest.py` otra vez.
- Ajusta `SYSTEM` en `api/index.py` (rol, tono y límites).
- Lee `api/index.py` y `ingest.py` para poder explicar cada decisión en el video y el informe.

## 6. Desplegar (obligatorio: el video debe mostrar producción)
1. `git init`, `git add .`, `git commit -m "AulaIA"`; crea un repositorio vacío en GitHub y haz `git push`. Verifica que `.env` NO se subió.
2. Vercel → Add New → Project → importa el repositorio → Environment Variables: las mismas 6 de `.env` → Deploy.
3. Supabase → Authentication → URL Configuration: Site URL = tu URL de Vercel; agrega la misma en Redirect URLs.
4. Abre `https://TU-APP.vercel.app/api/health` → `configured: true`.
5. Si cargaste documentos con la misma base de Supabase, ya están disponibles (local y nube comparten la base).

## 7. Entrega
1. Crea un usuario de prueba para el docente en la app desplegada (con "Confirm email" desactivado).
2. Toma las 5 capturas del informe en la app **desplegada** y guárdalas en `informe/capturas/`.
3. Completa `DATOS` en `informe/generar_informe.py` y ejecuta `python generar_informe.py` (necesita `pip install reportlab`).
4. Graba el video (máx. 3 min): Win + Alt + R (Xbox Game Bar) o OBS Studio. Muestra la URL pública, registro/login, RAG con fuente, clima, historial tras recargar y el segundo usuario. Usa el guion de 3 minutos de la conversación.
5. Texto en línea de la entrega: URL, usuario de prueba, repositorio y video. Adjunta el PDF.

## Problemas frecuentes
| Síntoma | Causa / solución |
| --- | --- |
| `configured: false` en `/api/health` | Falta una variable en `.env` (local) o en Vercel (nube). |
| Error de conexión a Postgres / IPv6 | Usa la cadena **Session pooler**, no la directa. |
| `password authentication failed` | `DB_PASSWORD` incorrecta; si la cambiaste, reinicia la base en Supabase → Database settings. |
| 429 / quota de Gemini | Límite del plan gratuito: espera un minuto o cambia `GEMINI_MODEL`. |
| "No hay pasajes relevantes" | No ejecutaste `ingest.py` o la base está vacía. |
| Registro pide confirmar correo | Desactiva "Confirm email" en Supabase Auth. |
