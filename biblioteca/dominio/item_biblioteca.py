from abc import ABC, abstractmethod

class ItemBiblioteca(ABC):
  """
   Classe abstracta: Define o que todo item da biblioteca tem e faz
  """
  def __init__(self, codigo, titulo):
    if not codigo or not str(codigo).strip():
      raise ValueError("O código não pode ser vazio")
    self.__codigo = str(codigo).strip()
    self.titulo = titulo   # usa o setter, por isso é válido
    self.__disponivel = True    
    # todo item novo começa disponível
    
  # Emcapsulamento: atributos privados, acesso por properties
  @property
  def codigo(self):
    return self.__codigo   # só leitura: o código não muda
  
  @property
  def titulo(self):
    return self.__titulo
  
  @titulo.setter
  def titulo(self, valor):
    if not valor or not valor.strip():
      raise ValueError("O título não pode ser vazio.")
    self.__titulo = valor.strip()
    
  @property
  def disponivel(self):
    return self.__disponivel
  
  # Estado: Só muda o flag; quem decide se pode empestar é a Biblioteca
  def marcar_emprestado(self):
    self.__disponivel = False
    
  def marcar_devolvido(self):
    self.__disponivel = True
    
  # Polimorfismo: cada subclassse é obrigada a implementar o seu prazo
  @abstractmethod
  def prazo_devolucao(self):
    """
    Devolve o prazo de devolução em 10 dias.
    """
    pass
  
  # Persistencia: Dados comuns: As subclasses acrescentam os seus 
  def para_dict(self):
    return {
      "codigo": self.__codigo,
      "titulo": self.__titulo,
      "disponivel": self.__disponivel,
    }
    
  def __str__(self):
    estado = "disponível" if self.__disponivel else "emprestado"
    return f"[{self.__codigo}] {self.__titulo} ({estado})"

    
    
    