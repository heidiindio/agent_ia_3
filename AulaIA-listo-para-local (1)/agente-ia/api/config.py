import os
from urllib.parse import quote

MARCADORES = ('[YOUR-DATABASE-PASSWORD]', '[YOUR-PASSWORD]')


def database_url():
    url = os.environ['DATABASE_URL']
    for marcador in MARCADORES:
        if marcador in url:
            password = os.environ.get('DB_PASSWORD')
            if not password:
                raise RuntimeError('Falta DB_PASSWORD en las variables de entorno')
            return url.replace(marcador, quote(password, safe=''))
    return url
