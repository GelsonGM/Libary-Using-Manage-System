
class Leitor:
  """
   Leitor da biblioteca: pessoa que pode pedir itens emprestados.
  """
  
  def __init__(self, id_leitor, nome, contacto=""):
    if not id_leitor or not str(id_leitor).strip():
      raise ValueError("O id do leitor não pode ser vazio.")
    self.__id_leitor = str(id_leitor).strip()
    self.nome = nome     # Passa pelo setter (validação)
    self.__contacto = contacto
    
  @property
  def id_leitor(self):
    """
    Identificador único do leitor (só leitura).
    """
    return self.__id_leitor    
  
  @property
  def nome(self):
    return self.__nome
  
  @nome.setter
  def nome(self, valor):
    """
    Altera o nome. Lança ValueError se for vazio.
    """
    if not valor or not valor.strip():
      raise ValueError("O nome não pode ser vazio.")
    self.__nome = valor.strip()
  
  @property
  def contacto(self):
    return self.__contacto
  
  @contacto.setter
  def contacto(self, valor):
    self.__contacto = valor
    
  def para_dict(self):
    """
    Converte o leitor num dicionário para guardar.
    """
    return {
      "id_leitor": self.__id_leitor,
      "nome": self.__nome,
      "contacto": self.__contacto,
    } 
    
  def __str__(self):
    return f"[{self.__id_leitor}] {self.__nome}"
    
  