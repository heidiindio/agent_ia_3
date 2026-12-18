# AulaIA · agente educativo con RAG

Proyecto para la Práctica #3. El agente responde preguntas sobre IA generativa, RAG y privacidad usando documentos propios. También puede consultar el clima mediante Open-Meteo.

## Arquitectura

```mermaid
flowchart LR
 U[Usuario] --> W[Interfaz web en Vercel]
 W --> A[Supabase Auth]
 W --> F[FastAPI en Vercel]
 F --> L[LangChain create_agent]
 L --> O[Gemini API]
 L --> R[Herramienta buscar_documentos]
 R --> P[(Supabase Postgres + pgvector)]
 L --> C[Herramienta clima_actual]
 C --> M[Open-Meteo]
 F --> P
 P --> S[PostgresSaver: checkpoints]
```

El navegador usa la clave pública de Supabase Auth. El servidor valida el JWT en cada petición y comprueba el `user_id` de la conversación antes de leer o escribir. Cada conversación tiene un UUID y un `thread_id` compuesto por usuario y conversación. Los checkpoints de LangGraph y el historial visible persisten en Postgres.

## Ejecución local

1. Crea un proyecto Supabase y copia `schema.sql` en el SQL Editor. Habilita registro por correo en Auth.
2. Crea un entorno: `py -m venv .venv` y luego `.venv\Scripts\activate` en Windows.
3. Instala dependencias: `pip install -r requirements.txt`.
4. Copia `.env.example` a `.env` y define las variables sin subir ese archivo.
5. Carga documentos: `python ingest.py`. Puedes añadir archivos `.txt`, `.md` o `.pdf` a `knowledge/` y ejecutar de nuevo el script.
6. Ejecuta `uvicorn api.index:app --reload` y abre `http://localhost:8000`.

## Variables de entorno

| Variable | Uso |
| --- | --- |
| `GOOGLE_API_KEY` | Gemini: modelo de chat y embeddings |
| `DATABASE_URL` | Conexión Postgres de Supabase; puede incluir `[YOUR-DATABASE-PASSWORD]` |
| `DB_PASSWORD` | Contraseña de Postgres cuando se usa el marcador anterior; solo servidor |
| `SUPABASE_URL` | URL del proyecto Supabase |
| `SUPABASE_ANON_KEY` | Clave pública para Auth; se envía al navegador |
| `GEMINI_MODEL` | Modelo de chat; valor por defecto `gemini-3.5-flash-lite` |

`DATABASE_URL` (si lleva la contraseña), `DB_PASSWORD` y `GOOGLE_API_KEY` son secretos. No se agregan a Git ni se envían al navegador. Para la conexión de Supabase usa el pooler en modo sesión si el acceso directo IPv6 no está disponible. La aplicación codifica automáticamente caracteres especiales de `DB_PASSWORD` al armar la URL.

## Fragmentado y búsqueda

`ingest.py` usa `RecursiveCharacterTextSplitter` con 800 caracteres y 120 de solapamiento (15 %). Este tamaño mantiene juntos párrafos explicativos cortos; el solapamiento conserva contexto en los límites sin duplicar demasiado. Se generan embeddings de 1536 dimensiones con `gemini-embedding-001` y se guardan en pgvector. La herramienta consulta los cuatro pasajes más cercanos por distancia coseno, descarta similitudes inferiores a 0,25 y devuelve texto y nombre del archivo fuente. El agente recibe instrucciones para no inventar citas y para ignorar instrucciones dentro del contenido recuperado.

## Despliegue en Vercel

1. Publica este directorio en un repositorio GitHub privado o público.
2. Importa el repositorio en Vercel como proyecto Python. Define las variables anteriores en Project Settings → Environment Variables.
3. Despliega. Comprueba `/api/health`: `configured` debe ser `true`.
4. Ejecuta `ingest.py` una vez contra la base en la nube (desde local con `.env`).
5. Crea dos cuentas, consulta RAG y clima, recarga la página y verifica que cada cuenta solo vea sus conversaciones.

## Pruebas sugeridas

- RAG: «¿Qué es RAG y por qué no garantiza respuestas correctas?» → debe citar `guia-ia-generativa.md`.
- Herramienta externa: «¿Qué temperatura hay ahora en Manta?» → debe usar Open-Meteo.
- Memoria: «¿Qué pregunté antes?» en la misma conversación, tras recargar.
- Aislamiento: entra con dos usuarios distintos; una URL de conversación ajena debe dar 404.

## Límites

El modelo puede alucinar aun con RAG. El umbral de similitud es heurístico. Gemini tiene límites de cuota en el plan gratuito y la primera llamada en una función sin actividad puede tardar más. Open-Meteo depende de red y puede no localizar ciudades ambiguas. No se incluye borrado automático del historial; conviene definir una política de retención para uso real.
