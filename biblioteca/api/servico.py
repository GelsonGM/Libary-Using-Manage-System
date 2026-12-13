"""
 Cria uma única Biblioteca e o repositório, partilhados por todas as views.
"""
from django.conf import settings
from persistencia.repositorio_sqlite import RepositorioSQLite


# o mesmo ficheiro de dados que o menu usa
CAMINHO = settings.BASE_DIR / "dados" / "biblioteca.db"

# criados uma só vez, quando o Django arranca; todas as views partilham a mesma Biblioteca
repositorio = RepositorioSQLite(str(CAMINHO))
biblioteca = repositorio.carregar()