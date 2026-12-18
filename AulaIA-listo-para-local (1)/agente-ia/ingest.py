"""Carga archivos .txt, .md y .pdf de knowledge/ en pgvector."""
import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader
from api.config import database_url

load_dotenv()
ROOT = Path(__file__).parent / 'knowledge'
splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=120,
    separators=['\n\n', '\n', '. ', ' ', ''])
embeddings = GoogleGenerativeAIEmbeddings(model='gemini-embedding-001', output_dimensionality=1536)

for path in sorted(ROOT.iterdir()):
    if path.suffix.lower() == '.pdf':
        text = '\n'.join(page.extract_text() or '' for page in PdfReader(path).pages)
    elif path.suffix.lower() in {'.txt', '.md'}:
        text = path.read_text(encoding='utf-8')
    else:
        continue
    chunks = splitter.split_text(text)
    vectors = embeddings.embed_documents(chunks)
    with psycopg.connect(database_url()) as conn, conn.cursor() as cur:
        cur.execute('DELETE FROM knowledge_chunks WHERE source=%s', (path.name,))
        for i, (content, vector) in enumerate(zip(chunks, vectors)):
            cur.execute('INSERT INTO knowledge_chunks (source,chunk_index,content,embedding) VALUES (%s,%s,%s,%s::vector)',
                        (path.name, i, content, str(vector)))
    print(f'{path.name}: {len(chunks)} fragmentos')
