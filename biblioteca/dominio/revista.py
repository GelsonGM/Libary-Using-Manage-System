from dominio.item_biblioteca import ItemBiblioteca

class Revista(ItemBiblioteca):
  """
    Revista (número da edição e editora). Prazo de devolução: 10 dias.
  """
  prazo_dias = 10
  
  def __init__(self, codigo, titulo, numero_edicao, editora):
    super().__init__(codigo, titulo)
    self.numero_edicao = numero_edicao     # Sem __: Passa pelo setter
    self.__editora = editora
    
  @property
  def numero_edicao(self):
    return self.__numero_edicao
  
  @numero_edicao.setter
  def numero_edicao(self, valor):
    """
    Altera o valor. Lança ValueError se não for um inteiro positivo.
    """
    if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
      raise ValueError("O número da edição deve ser um inteiro positivo.")
    self.__numero_edicao = valor
  
  @property
  def editora(self):
    return self.__editora
  
  def prazo_devolucao(self):
    """
    Devolve o prazo da Revista (10 dias).
    """
    return self.prazo_dias
  
  def para_dict(self):
   dados = super().para_dict()
   dados["tipo"] = "Revista"
   dados["numero_edicao"] = self.__numero_edicao
   dados["editora"] = self.__editora
   return dados
    