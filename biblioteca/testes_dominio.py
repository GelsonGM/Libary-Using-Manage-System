"""
from dominio.item_biblioteca import ItemBiblioteca
from dominio.excecoes import ItemIndisponivelException

try:
  ItemBiblioteca("L1", "Teste")
except TypeError as e:
  print("Ok, classe abstracta:", e)
  
try:
  raise ItemIndisponivelException("Dom Casmurro")
except ItemIndisponivelException as e:
  print("Ok, excepção:", e.get_mensagem())
"""

"""
from dominio.livro import Livro
from dominio.revista import Revista
from dominio.dvd import DVD

itens = [
 Livro("L1", "Dom Casmurro", "Machado de Assis", "123"),
 Revista("R1", "National Geographic", 45, "NatGeo"),
 DVD("D1", "Matrix", 136, "Wachowski"),
]

for item in itens:
  print(item, "->", item.prazo_devolucao(), "dias")
"""
       
from datetime import date, timedelta
from dominio.livro import Livro
from dominio.revista import Revista
from dominio.dvd import DVD
from dominio.leitor import Leitor
from dominio.emprestimo import Emprestimo

leitor = Leitor("U1", "Ana")
livro = Livro("L1", "Dom Casmurro", "Machado de Assis", "123")
revista = Revista("R1", "National Geographic", 45, "NatGeo")

# 40 dias atrás, prazo de 30 dias: atrasado 10 dias
e1 = Emprestimo(livro, leitor, date.today() - timedelta(days=40))
print(e1, "| atrasado:", e1.esta_atrasado(), "| dias:", e1.dias_atraso())

# emprestado hoje: sem atraso
e2 = Emprestimo(revista, leitor)
print(e2, "| atrasado:", e2.esta_atrasado(), "| dias:", e2.dias_atraso())

# devolver duas vezes: a segunda tem de dar erro
e2.registar_devolucao()
try:
    e2.registar_devolucao()
except ValueError as erro:
    print("OK:", erro)

# valores inválidos têm de ser rejeitados
for criar in (lambda: DVD("D1", "Matrix", -5, "Wachowski"),
              lambda: Revista("R2", "Time", 0, "Time Inc")):
    try:
        criar()
    except ValueError as erro:
        print("OK:", erro)


from datetime import date, timedelta
from dominio.biblioteca import Biblioteca
from dominio.livro import Livro
from dominio.revista import Revista
from dominio.leitor import Leitor
from dominio.excecoes import ItemIndisponivelException

b = Biblioteca()
b.registar_item(Livro("L1", "Dom Casmurro", "Machado de Assis", "123"))
b.registar_item(Revista("R1", "National Geographic", 45, "NatGeo"))
b.registar_leitor(Leitor("U1", "Ana"))
b.registar_leitor(Leitor("U2", "Bruno"))

print("Pesquisa 'casm':", [str(i) for i in b.pesquisar_itens("casm")])

b.emprestar("L1", "U1", date.today() - timedelta(days=40))   # atrasado
b.emprestar("R1", "U2")                                      # em dia

try:
    b.emprestar("L1", "U2")                                  # já emprestado
except ItemIndisponivelException as e:
    print("OK:", e)

print("Atrasados:")
for e in b.listar_atrasados():
    print(" ", e, "| dias:", e.dias_atraso())

b.devolver("L1")
print("Depois de devolver, atrasados:", len(b.listar_atrasados()))