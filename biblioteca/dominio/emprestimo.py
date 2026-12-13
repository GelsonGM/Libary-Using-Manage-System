from datetime import date, timedelta

class Emprestimo:
  """
   Empréstimo de um item a um leitor. Calcula a data prevista de devolução a partir do prazo do item. 
  """
  
  def __init__(self, item, leitor, data_emprestimo=None):
    """
     Cria o empréstimo. A data prevista é a data do empréstimo mais o prazo do item (polimorfismo).
    """
    self.__item = item
    self.__leitor = leitor
    self.__data_emprestimo = data_emprestimo or date.today()
    # Polimorfismo: O empréstimo não sabe se o item é Livro, Revista ou DVD, só pede o prazo e cada tipo responde com o seu.
    self.__data_prevista = self.__data_emprestimo + timedelta(
      days=item.prazo_devolucao()
    )
    self.__data_devolucao = None      # Só existe depois da devolução
    
  @property
  def item(self):
    return self.__item
    
  @property
  def leitor(self):
    return self.__leitor
    
  @property
  def data_emprestimo(self):
    return self.__data_emprestimo
    
  @property
  def data_prevista(self):
    return self.__data_prevista
    
  @property
  def data_devolucao(self):
    return self.__data_devolucao
    
  def esta_em_aberto(self):
    """
     Verdadeiro enquanto o item não foi devolvido.
    """
    return self.__data_devolucao is None
    
  def registar_devolucao(self, data=None):
    """
     Regista a data de devolução. Lança ValueError se já foi devolvido.
    """
    if not self.esta_em_aberto():
      raise ValueError("Este empréstimo já foi devolvido.")
    self.__data_devolucao = data or date.today()
      
  def esta_atrasado(self, hoje=None):
    """
     Verdadeiro se está em aberto e a data prevista já passou.
    """
    hoje = hoje or date.today()
    return self.esta_em_aberto() and hoje > self.__data_prevista
    
  def dias_atraso(self, hoje=None):
    """
     Número de dias de atraso (0 se não está atrasado).
    """
    hoje = hoje or date.today()
    if not self.esta_atrasado(hoje):
      return 0
    return (hoje - self.__data_prevista).days
    
  def para_dict(self):
    """
     Guarda o código do item, o id do leitor e as datas em texto (não guarda objectos).
    """
    return {
      "codigo_item": self.__item.codigo,
      "id_leitor": self.__leitor.id_leitor,
      "data_emprestimo": self.__data_emprestimo.isoformat(),
      "data_prevista": self.__data_prevista.isoformat(),
      "data_devolucao": (
        self.__data_devolucao.isoformat() if self.__data_devolucao else None
      ),
    }
    
  def __str__(self):
    estado = "em aberto" if self.esta_em_aberto() else "devolvido"
    return (f"{self.__item.titulo} -> {self.__leitor.nome} " 
            f"(previsto: {self.__data_prevista}, {estado})")
  