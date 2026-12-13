from dominio.livro import Livro
from dominio.revista import Revista
from dominio.dvd import DVD
from dominio.leitor import Leitor
from dominio.excecoes import (
  ItemIndisponivelException,
  ItemNaoEncontradoException,
  LeitorNaoEncontradoException
)

def ler_interiro(mensagem):
  """
   Repete a pergunta até o utilizador escrever um número inteiro.
  """
  while True:
    try:
      return int(input(mensagem))
    except ValueError:
      print("Valor inválido. Escreve um número inteiro.")
      
class MenuConsola:
  """
   Menu em consola. Só pede dados e mostra resultados; as regras ficam na Biblioteca.
  """
  
  def __init__(self, biblioteca, repositorio):
    self.__biblioteca = biblioteca
    self.__repositorio = repositorio
    
  def executar(self):
    """
     Ciclo principal: mostra o menu, executa a opção e converte as excepções em mensagens.
    """
    opcoes = {
      "1": self.__registar_item,
      "2": self.__registar_leitor,
      "3": self.__pesquisar_itens,
      "4": self.__listar_itens,
      "5": self.__emprestar,
      "6": self.__devolver,
      "7": self.__listar_atrasados,
    }
    while True:
      self.__mostrar_menu()
      escolha = input("Opção: ").strip()
      if escolha == "0":
        print("Até breve!")
        break
      acao = opcoes.get(escolha)
      if acao is None:
        print("Opção inválida.")
        continue
      try:
        acao()
        self.__repositorio.guardar(self.__biblioteca)
      except (ValueError,
              ItemIndisponivelException,
              ItemNaoEncontradoException,
              LeitorNaoEncontradoException) as erro:
        # as excepções do domínio viram mensagens amigáveis
        print(f"Error: {erro}")
        
  def __mostrar_menu(self):
    print("\n=== BIBLIOTECA ===")
    print("1. Registar item (livro, revista, DVD)")
    print("2. Registar leitor")
    print("3. Pesquisar itens")
    print("4. Listar itens")
    print("5. Emprestar")
    print("6. Devolver")
    print("7. Empréstimos em atraso")
    print("0. Sair")
    
  def __registar_item(self):
    tipo = input("Tipo (1 - Livro, 2 - Revista, 3 - DVD): ").strip()
    if tipo not in ("1", "2", "3"):
      print("Tipo inválido.")
      return
    codigo = input("Código: ")
    titulo = input("Título: ")
    if tipo == "1":
      autor = input("Autor: ")
      isbn = input("ISBN: ")
      item = Livro(codigo, titulo, autor, isbn)
    elif tipo == "2":
      edicao = ler_interiro("Numero da edição: ")
      editora = input("Editora: ")
      item = Revista(codigo, titulo, edicao, editora)
    else:
      duracao = ler_interiro("Duracção (minutos): ")
      realizador = input("Realizador: ")
      item = DVD(codigo, titulo, duracao, realizador)
    self.__biblioteca.registar_item(item)
    print("Item registado:", item)
              
  def __registar_leitor(self):
    id_leitor = input("Id do leitor: ")
    nome = input("Nome do leitor: ")
    contacto = input("Contacto: ")
    leitor = Leitor(id_leitor, nome, contacto)
    self.__biblioteca.registar_leitor(leitor)
    print("Leitor registado:", leitor)
    
  def __pesquisar_itens(self):
    termo = input("Pesquisar (título ou código): ")
    resultados = self.__biblioteca.pesquisar_itens(termo)
    if not resultados:
      print("Nenhum item encontrado.")
    for item in resultados:
      print(" ", item)
      
  def __listar_itens(self):
    itens = self.__biblioteca.listar_itens()
    if not itens:
      print("Não há itens registados.")
    for item in itens:
      # Polimorfismo: cada tipo responde com o seu prazo
      print(" ", item, f"| Prazo: {item.prazo_devolucao()} dias")
      
  def __emprestar(self):
    codigo = input("Código do item: ")
    id_leitor = input("Id do leitor: ")
    emprestimo = self.__biblioteca.emprestar(codigo, id_leitor)
    print("Empréstimo registado. Devolver até", emprestimo.data_prevista)
    
  def __devolver(self):
    codigo = input("Código do item a devolver: ")
    emprestimo = self.__biblioteca.devolver(codigo)
    print("Item Devolvido:", emprestimo.item.titulo)
    
  def __listar_atrasados(self):
    atrasados = self.__biblioteca.listar_atrasados()
    if not atrasados:
      print("Não há mepréstimos em atraso.")
    for e in atrasados:
      print(f" {e.item.titulo} | {e.leitor.nome} | {e.dias_atraso()} dias de atraso")