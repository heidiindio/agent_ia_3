"""Comprueba que tu entorno local está bien configurado, paso por paso."""
import os
import sys

from dotenv import load_dotenv

load_dotenv()
ok = True


def paso(nombre, fn):
    global ok
    try:
        print(f'[OK]    {nombre}' + (f' -> {r}' if (r := fn()) else ''))
    except Exception as e:  # noqa: BLE001
        ok = False
        print(f'[ERROR] {nombre} -> {type(e).__name__}: {str(e)[:300]}')


def variables():
    faltan = [k for k in ('GOOGLE_API_KEY', 'DATABASE_URL', 'SUPABASE_URL', 'SUPABASE_ANON_KEY') if not os.getenv(k)]
    if any(m in os.getenv('DATABASE_URL', '') for m in ('[YOUR-DATABASE-PASSWORD]', '[YOUR-PASSWORD]')) and not os.getenv('DB_PASSWORD'):
        faltan.append('DB_PASSWORD')
    if faltan:
        raise RuntimeError('Faltan en .env: ' + ', '.join(faltan))


def base_datos():
    import psycopg
    from api.config import database_url
    with psycopg.connect(database_url(), connect_timeout=10) as c, c.cursor() as cur:
        cur.execute("select extname from pg_extension where extname='vector'")
        if not cur.fetchone():
            raise RuntimeError('Falta la extensión vector: ejecuta schema.sql en Supabase')
        cur.execute("select to_regclass('public.knowledge_chunks'), to_regclass('public.conversations'), to_regclass('public.chat_messages')")
        if None in cur.fetchone():
            raise RuntimeError('Faltan tablas: ejecuta schema.sql en el SQL Editor de Supabase')
        cur.execute('select count(*) from knowledge_chunks')
        n = cur.fetchone()[0]
    return f'{n} fragmentos en knowledge_chunks' + ('' if n else '  (ejecuta: python ingest.py)')


def supabase_auth():
    import httpx
    r = httpx.get(os.environ['SUPABASE_URL'].rstrip('/') + '/auth/v1/settings', headers={'apikey': os.environ['SUPABASE_ANON_KEY']}, timeout=10)
    r.raise_for_status()
    return 'registro por correo: ' + ('activado' if not r.json().get('disable_signup') else 'DESACTIVADO')


def gemini_chat():
    from langchain_google_genai import ChatGoogleGenerativeAI
    m = os.getenv('GEMINI_MODEL', 'gemini-3.5-flash-lite')
    out = ChatGoogleGenerativeAI(model=m).invoke('Responde solo: listo').content
    return f'{m} respondió'


def gemini_embeddings():
    from langchain_google_genai import GoogleGenerativeAIEmbeddings
    v = GoogleGenerativeAIEmbeddings(model='gemini-embedding-001', output_dimensionality=1536).embed_query('prueba')
    if len(v) != 1536:
        raise RuntimeError(f'dimensión {len(v)} != 1536')
    return 'vector de 1536 dimensiones'


paso('Variables de entorno', variables)
if ok:
    paso('Conexión a Postgres y tablas', base_datos)
    paso('Supabase Auth', supabase_auth)
    paso('Gemini (chat)', gemini_chat)
    paso('Gemini (embeddings)', gemini_embeddings)
print('\nTodo listo. Ejecuta: .\\run_local.ps1' if ok else '\nCorrige los errores marcados y vuelve a ejecutar: python check_env.py')
sys.exit(0 if ok else 1)
