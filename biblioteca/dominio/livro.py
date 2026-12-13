from dominio.item_biblioteca import ItemBiblioteca 

class Livro(ItemBiblioteca):
  """
   Livro (autor e ISBN). Prazo de devolução: 30 dias.
  """
  prazo_dias = 30
  
  def __init__(self, codigo, titulo, autor, isbn):
    # 1. O pai guarda o que é comum (código, título, disponível)
    super().__init__(codigo, titulo)
    # 2. A subclasse guarda só o que é dela
    self.autor = autor
    self.__isbn = isbn
  
  @property
  def autor(self):
    return self.__autor
  
  @autor.setter
  def autor(self, valor):
    if not valor or not valor.strip():
      raise ValueError("O autor não pode ser vazio.")
    self.__autor = valor.strip()
  
  @property
  def isbn(self):
    return self.__isbn
  
  # Implementa o método abstrato: É aqui que o polimorfismo
  def prazo_devolucao(self):
    """
    Devolve o prazo do Livro (30 dias).
    """
    return self.prazo_dias
  
  def para_dict(self):
    """
    Dados do item, mais o campo 'tipo' usado para recriar a subclasse certa ao carregar.
    """
    dados = super().para_dict()   # Reaproveita os dados do pai
    dados["tipo"] = "Livro"       # Para saber que classe cria ao carregar
    dados["autor"] = self.__autor
    dados["isbn"] = self.__isbn
    return dados
    
    
  
    
    