from dominio.livro import Livro
from dominio.revista import Revista
from dominio.dvd import DVD


def item_de_dict(d):
  """
   Cria o item certo (Livro, Revista ou DVD) a partir do campo 'tipo' guardado no ficheiro.
  """
  tipo = d ["tipo"]
  if tipo == "Livro":
    return Livro(d["codigo"], d["titulo"], d["autor"], d["isbn"])
  if tipo == "Revista":
    return Revista(d["codigo"], d["titulo"], d["numero_edicao"], d["editora"])
  if tipo == "DVD":
    return DVD(d["codigo"], d["titulo"], d["duracao_min"], d["realizador"])
  raise ValueError(f"Tipo de item desconhecido: {tipo}")