import json
import os
from datetime import date

from dominio.biblioteca import Biblioteca
from dominio.leitor import Leitor
from persistencia.fabrica_itens import item_de_dict


class RepositorioJSON:
  """
   Guarda e carrega a biblioteca num ficheiro JSON.
  """
  
  def __init__(self, caminho):
    self.__caminho = caminho
    
  def guardar(self, biblioteca):
    """
     Escreve num ficheiro temporário e substitui o original, para não o corromper se falhar.
    """
    dados = {
      "itens": [i.para_dict() for i in biblioteca.listar_itens()],
      "leitores": [l.para_dict() for l in biblioteca.listar_leitores()],
      "emprestimos": [e.para_dict() for e in biblioteca.listar_emprestimos()],
    }
    pasta = os.path.dirname(self.__caminho)
    if pasta:
      os.makedirs(pasta, exist_ok=True)
    # Escreve num ficheiro temporário e só depois substitui:
    # Se o programa falhar a meio, o ficheiro bom não fica corrompido
    temporario = self.__caminho + ".tmp"
    with open(temporario, "w", encoding="utf-8") as f:
      json.dump(dados, f, ensure_ascii=False, indent=2)
    os.replace(temporario, self.__caminho)
    
  def carregar(self):
    """
     Devolve uma Biblioteca com os dados do ficheiro (vazia se não existe).
    """
    biblioteca = Biblioteca()
    # Sem ficheiro, ou ficheiro vazio: Começa com a biblioteca vazia
    if not os.path.exists(self.__caminho) or os.path.getsize(self.__caminho) == 0:
      return biblioteca
    with open(self.__caminho, "r", encoding="utf-8") as f:
      try:
        dados = json.load(f)
      except json.JSONDecodeError:
        raise ValueError(
          f" O ficheiro de dados está comrrompido: {self.__caminho}"
        )
    
    for d in dados["itens"]:
      biblioteca.registar_item(item_de_dict(d))
    for d in dados["leitores"]:
      biblioteca.registar_leitor(
        Leitor(d["id_leitor"], d["nome"], d["contacto"])
      )
    for d in dados["emprestimos"]:
      devolucao = d["data_devolucao"]
      biblioteca.restaurar_emprestimo(
        d["codigo_item"],
        d["id_leitor"],
        date.fromisoformat(d["data_emprestimo"]),
        date.fromisoformat(devolucao) if devolucao else None,
      )
    return biblioteca
    