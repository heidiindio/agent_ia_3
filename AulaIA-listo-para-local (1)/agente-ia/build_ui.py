"""Sincroniza la interfaz HTML con el módulo incluido en la función Vercel."""
from pathlib import Path

root = Path(__file__).parent
html = (root / 'public' / 'index.html').read_text(encoding='utf-8')
(root / 'api' / 'ui.py').write_text('INDEX_HTML = ' + repr(html) + '\n', encoding='utf-8')
