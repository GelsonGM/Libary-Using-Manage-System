from abc import ABC, abstractmethod

class ItemBiblioteca(ABC):
  """
   Classe abstracta de qualquer item da biblioteca. Guarda os dados comuns (código, título, disponibilidade) e obriga cada subclasse a definir o seu prazo de devolução (polimorfismo).
  """
  def __init__(self, codigo, titulo):
    """
     Cria o item, disponível. Lança ValueError se o código ou o título forem vazios.
    """
    if not codigo or not str(codigo).strip():
      raise ValueError("O código não pode ser vazio")
    self.__codigo = str(codigo).strip()
    self.titulo = titulo   # usa o setter, por isso é válido
    self.__disponivel = True    
    # todo item novo começa disponível
    
  # Emcapsulamento: atributos privados, acesso por properties
  @property
  def codigo(self):
    """
     Código único do item (só leitura).
    """
    return self.__codigo   # só leitura: o código não muda
  
  @property
  def titulo(self):
    """
    Título do item.
    """
    return self.__titulo
  
  @titulo.setter
  def titulo(self, valor):
    """
    Altera o título. Lança ValueError se for vazio.
    """
    if not valor or not valor.strip():
      raise ValueError("O título não pode ser vazio.")
    self.__titulo = valor.strip()
    
  @property
  def disponivel(self):
    """
    Indica se o item pode ser emprestado.
    """
    return self.__disponivel
  
  # Estado: Só muda o flag; quem decide se pode empestar é a Biblioteca
  def marcar_emprestado(self):
    """
    Actualiza o estado do item. Quem decide se pode emprestar é a Biblioteca.
    """
    self.__disponivel = False
    
  def marcar_devolvido(self):
    """
      Actualiza o estado do item.
    """
    self.__disponivel = True
    
  # Polimorfismo: cada subclassse é obrigada a implementar o seu prazo
  @abstractmethod
  def prazo_devolucao(self):
    """
     Devolve o prazo de devolução em dias. Cada subclasse implementa o seu.
    """
    pass
   
  def para_dict(self):
    """
     Converte o item num dicionário para guardar em ficheiro ou base de dados.
    """
    return {
      "codigo": self.__codigo,
      "titulo": self.__titulo,
      "disponivel": self.__disponivel,
    }
    
  def __str__(self):
    estado = "disponível" if self.__disponivel else "emprestado"
    return f"[{self.__codigo}] {self.__titulo} ({estado})"

    
    
    