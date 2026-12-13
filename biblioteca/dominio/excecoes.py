"""
 Excepções do domínio da biblioteca.
"""
class ItemIndisponivelException(Exception):
  """
  Lançada quando se tenta emprestar um item que já está emprestado
  """
  
  def __init__(self, titulo):
    self.__titulo = titulo
    # passa a mensagem ao construtor de Exception: é o que aparece em str(erro)
    super().__init__(f"O item '{titulo}' já foi emprestado.")
  @property
  def titulo(self):
    return self.__titulo
  def get_mensagem(self):
    return str(self)
  
  
class ItemNaoEncontradoException(Exception):
  """
   Lançada quando se tenta procurar por um item com um código que não existe
  """
  def __init__(self, codigo):
    super().__init__(f"Não existe nunhum item com o código '{codigo}'.")
  
class LeitorNaoEncontradoException(Exception):
  """
   Lançada quando não existe  nenhum leitor com o id indicado.
  """
  def __init__(self, id_leitor):
    super().__init__(f"Não existe nehum leitor com o id '{id_leitor}'.")
    