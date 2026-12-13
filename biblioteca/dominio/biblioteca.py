from dominio.emprestimo import Emprestimo
from dominio.excecoes import (
  ItemIndisponivelException,
  ItemNaoEncontradoException,
  LeitorNaoEncontradoException,
)

class Biblioteca:
  """
   Coordena itens, leitores e empréstimos. Contém as regras do domínio: registar, pesquisar, emprestar, devolver e listar atrasos.
  """
  def __init__(self):
    # Dicionários: Pesquisa directa pelo código/id, sem percorrer tudo
    self.__itens = {}
    self.__leitores = {}
    self.__emprestimos = []
    
  # ------- Registo -------
  def registar_item(self, item):
    """
     Regista o item. Lança ValueError se o código ou (id) já existem.
    """
    if item.codigo in self.__itens:
      raise ValueError(f"Já existe um item com o código '{item.codigo}'.")
    self.__itens[item.codigo] = item
    
  def registar_leitor(self, leitor):
    """
     Regista o leitor. Lança ValueError se o código ou (id) já existem.
    """
    if leitor.id_leitor in self.__leitores:
      raise ValueError(f"Já existe um leitor com o id '{leitor.id_leitor}'.")
    self.__leitores[leitor.id_leitor] = leitor
  
  # ------- Consulta -------
  def obter_item(self, codigo):
    """
     Devolve o item (ou leitor). Lança a excepção de 'não encontrado' se não existir.
    """
    if codigo not in self.__itens:
      raise ItemNaoEncontradoException(codigo)
    return self.__itens[codigo]
  
  def obter_leitor(self, id_leitor):
    """
     Devolve o item (ou leitor). Lança a excepção de 'não encontrado' se não existir.
    """
    if id_leitor not in self.__leitores:
      raise LeitorNaoEncontradoException(id_leitor)
    return self.__leitores[id_leitor]
  
  def pesquisar_itens(self, termo):
    """
     Procura por parte do título ou do código, sem distinguir maiúsculas.
    """
    termo = termo.strip().lower()
    return [
      item for item in self.__itens.values()
      if termo in item.titulo.lower() or termo in item.codigo.lower()
    ]
  
  # Devolvem cópias: O menu não mexe nas listas internas
  def listar_itens(self):
    """
     Devolve uma cópia da lista, para não expor a colecção interna.
    """
    return list(self.__itens.values())
  
  def listar_leitores(self):
    """
     Devolve uma cópia da lista, para não expor a colecção interna.
    """
    return list(self.__leitores.values())
  
  def listar_emprestimos(self):
    """
     Devolve uma cópia da lista, para não expor a colecção interna.
    """
    return list(self.__emprestimos)
  
  # ------- Operações ------- 
  def emprestar(self, codigo_item, id_leitor, data=None):
    """
     Empresta o item ao leitor. Lança ItemIndisponivelException se o item já está emprestado.
    """
    item = self.obter_item(codigo_item)
    leitor = self.obter_leitor(id_leitor)
    # A regra do domínio vive aqui: Valida antes de criar o empréstimo
    if not item.disponivel:
      raise ItemIndisponivelException(item.titulo)
    emprestimo = Emprestimo(item, leitor, data)
    item.marcar_emprestado()
    self.__emprestimos.append(emprestimo)
    return emprestimo

  def devolver(self, codigo_item, data=None):
    """
     Regista a devolução do item. Lança ValueError se não há empréstimo em aberto.
    """
    for emprestimo in self.__emprestimos:
      if emprestimo.item.codigo == codigo_item and emprestimo.esta_em_aberto():
        emprestimo.registar_devolucao(data)
        emprestimo.item.marcar_devolvido()
        return emprestimo
    raise ValueError("Não há nenhum empréstimo em aberto para este item.")
  
  def listar_atrasados(self, hoje=None):
    """
     Empréstimos em atraso, do mais atrasado para o menos atrasado.
    """
    atrasados = [e for e in self.__emprestimos if e.esta_atrasado(hoje)]
    # Os mais atrasados primeiro
    return sorted(atrasados, key=lambda e: e.dias_atraso(hoje), reverse=True)
  
  def restaurar_emprestimo(self, codigo_item, id_leitor, data_emprestimo, data_devolucao=None):
    """
     Recria um empréstimo lido do ficheiro, sem validar a disponibilidade.
    """
    item = self.obter_item(codigo_item)
    leitor = self.obter_leitor(id_leitor)
    emprestimo = Emprestimo(item, leitor, data_emprestimo)
    if data_devolucao is None:
      item.marcar_emprestado()      # Em aberto: o item fica indisponível
    else:
      emprestimo.registar_devolucao(data_devolucao)
    self.__emprestimos.append(emprestimo)
  