# Cómo construimos AulaIA, paso a paso

Esta guía acompaña el código del ZIP. AulaIA es un proyecto educativo: LangChain decide cuándo consultar documentos propios (RAG) o el clima, y guarda conversaciones separadas por usuario.

## 1. Elegir la arquitectura

Usamos una interfaz web sencilla en HTML y JavaScript, una API FastAPI en Python, LangChain `create_agent`, Gemini para chat y embeddings, Supabase para Auth y Postgres/pgvector, Open-Meteo para clima y Vercel para publicar. El diagrama y las decisiones están en `agente-ia/README.md`.

## 2. Crear los servicios

Creamos un proyecto Supabase independiente y ejecutamos `agente-ia/schema.sql` en SQL Editor. Esto crea las tablas de conversaciones, mensajes, checkpoints y fragmentos vectoriales. Activamos Auth por correo. Creamos una clave de Google AI Studio para Gemini y un proyecto Vercel conectado al repositorio GitHub.

Cada persona debe crear **sus propios proyectos y claves**. Este ZIP no contiene credenciales. El proveedor de correo integrado de Supabase tiene un límite bajo; para muchos registros seguidos se necesita SMTP propio.

## 3. Preparar el proyecto en local

En Windows, dentro de `agente-ia/`:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Rellena `.env` con tus propios valores. Nunca lo subas a Git ni lo compartas. La lista de variables y su función está en el README.

## 4. Crear la base de conocimiento RAG

Escribimos documentos en `knowledge/` sobre IA generativa y privacidad. `ingest.py` lee `.md`, `.txt` y `.pdf`, los divide en fragmentos de 800 caracteres con 120 de solapamiento, crea embeddings de 1536 dimensiones y los guarda en pgvector. Ejecuta:

```powershell
python ingest.py
```

Para agregar un tema, pon otro archivo en `knowledge/` y vuelve a ejecutar el comando. Actualmente no hay formulario de carga dentro de la web.

## 5. Construir el agente y las herramientas

`api/index.py` crea el agente con `create_agent` y un prompt que define su tema y límites. La herramienta de búsqueda devuelve pasajes con el nombre de su archivo; la del clima consulta Open-Meteo. El agente decide cuál usar según la pregunta. El texto recuperado se trata como información, no como instrucciones.

## 6. Guardar sesiones y separar usuarios

Supabase Auth permite registro e inicio de sesión. La API verifica el token y la propiedad de cada conversación. `PostgresSaver` guarda memoria con un `thread_id` por conversación; Postgres conserva el historial visible. La página permite abrir una conversación anterior y continuarla.

## 7. Ejecutar y probar localmente

```powershell
python build_ui.py
uvicorn api.index:app --reload
```

Abre `http://localhost:8000`. Prueba una pregunta de RAG, otra de clima y una segunda pregunta dentro del mismo chat. Entra con dos usuarios distintos para comprobar que no compartan conversaciones. Si usas confirmación por correo, configura la URL de redirección local en Supabase Auth.

## 8. Publicar

Sube el código a GitHub sin `.env`. Importa el repositorio en Vercel, configura allí las variables de entorno y despliega. Configura en Supabase Auth la URL pública y las URLs de redirección. Comprueba `/api/health` y carga los documentos con `ingest.py` contra la base en la nube.

## 9. Evidencias para la tarea

La entrega académica necesita además capturas reales de RAG, clima, historial y dos usuarios; un informe PDF; un video de máximo tres minutos; y una cuenta de prueba para el docente. Esas evidencias deben hacerse con la instalación y cuentas de quien presenta el trabajo.

Proyecto de referencia: https://aulaia-practica-3.vercel.app/ · Repositorio: https://github.com/VastAndriman/aulaia-practica-3
