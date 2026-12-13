from dominio.item_biblioteca import ItemBiblioteca  

class DVD(ItemBiblioteca):
  
  """
   DVD: item com duração por minuto e realizador. Prazo de 10 dias.
  """
  prazo_dias = 10
  
  def __init__(self, codigo, titulo, duracao_min, realizador):
    # 1. O pai guarda o que é comum (código, título, disponível)
    super().__init__(codigo, titulo)
    # 2. A subclasse guarda só o que é dela
    self.duracao_min = duracao_min     # Sem __: Passa pelo setter
    self.__realizador = realizador
  
  @property
  def duracao_min(self):
    return self.__duracao_min
  
  @duracao_min.setter
  def duracao_min(self, valor):
    """
    Altera o valor. Lança ValueError se não for um inteiro positivo.
    """
    # bool é subclasse de int em python, por isso excluímos Tru/False
    if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
      raise ValueError("A duração deve ser um número inteiro positivo.")
    self.__duracao_min = valor
  
  @property
  def realizador(self):
    return self.__realizador
  
  # Implementa o método abstrato: É aqui que o polimorfismo
  def prazo_devolucao(self):
    return self.prazo_dias
  
  def para_dict(self):
    """
    Dados do item, mais o campo 'tipo' usado para recriar a subclasse certa ao carregar.
    """
    dados = super().para_dict()   # Reaproveita os dados do pai
    dados["tipo"] = "DVD"       # Para saber que classe cria ao carregar
    dados["duracao_min"] = self.__duracao_min
    dados["realizador"] = self.__realizador
    return dados