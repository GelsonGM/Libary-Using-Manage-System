import os

from menu.menu_console import MenuConsola
from persistencia.repositorio_sqlite import RepositorioSQLite

CAMINHO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "dados", "biblioteca.db")

def main():
  repositorio = RepositorioSQLite(CAMINHO)
  biblioteca = repositorio.carregar()
  MenuConsola(biblioteca, repositorio).executar()
  
if __name__ == "__main__":
  main()