import os 
import sqlite3
from datetime import date

from dominio.biblioteca import Biblioteca
from dominio.leitor import Leitor
from persistencia.fabrica_itens import item_de_dict

ESQUEMA = """
CREATE TABLE IF NOT EXISTS itens (
    codigo        TEXT PRIMARY KEY,
    tipo          TEXT NOT NULL,
    titulo        TEXT NOT NULL,
    autor         TEXT,
    isbn          TEXT,
    numero_edicao INTEGER,
    editora       TEXT,
    duracao_min   INTEGER,
    realizador    TEXT
);
CREATE TABLE IF NOT EXISTS leitores (
    id_leitor TEXT PRIMARY KEY,
    nome      TEXT NOT NULL,
    contacto  TEXT
);
CREATE TABLE IF NOT EXISTS emprestimos (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo_item     TEXT NOT NULL REFERENCES itens(codigo),
    id_leitor       TEXT NOT NULL REFERENCES leitores(id_leitor),
    data_emprestimo TEXT NOT NULL,
    data_devolucao  TEXT
);
"""


class RepositorioSQLite:
  """
   Guarda e carrega a Biblioteca numa base de dados SQLite (itens, leitores e empréstimos).
  """
  
  def __init__(self, caminho):
    self.__caminho = caminho
    
  def __ligar(self):
    pasta = os.path.dirname(self.__caminho)
    if pasta:
      os.makedirs(pasta, exist_ok=True)
    ligacao = sqlite3.connect(self.__caminho)
    ligacao.row_factory = sqlite3.Row     # Linhas acessíveis por nome
    ligacao.execute("PRAGMA foreign_keys = ON")
    ligacao.executescript(ESQUEMA)        # Cria as tabelas se não existirem
    return ligacao
  
  def guardar(self, biblioteca):
    """
     Grava tudo numa transacção: ou grava tudo, ou nada.
    """
    ligacao = self.__ligar()
    try:
      # 'with' faz commit se correr bem e rollback se houver erro
      with ligacao:
        # Apaga na ordem certa: Os empréstimos dependem dos outros
        ligacao.execute("DELETE FROM emprestimos")
        ligacao.execute("DELETE FROM itens")
        ligacao.execute("DELETE FROM leitores")
        
        for item in biblioteca.listar_itens():
          d = item.para_dict()
          ligacao.execute(
            "INSERT INTO itens (codigo, tipo, titulo, autor, isbn, "
            "numero_edicao, editora, duracao_min, realizador) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (d["codigo"], d["tipo"], d["titulo"], d.get("autor"),
            d.get("isbn"), d.get("numero_edicao"), d.get("editora"),
            d.get("duracao_min"), d.get("realizador")),
          )
        for leitor in biblioteca.listar_leitores():
          d = leitor.para_dict()
          ligacao.execute(
            "INSERT INTO leitores (id_leitor, nome, contacto) "
            "VALUES (?, ?, ?)",
            (d["id_leitor"], d["nome"], d["contacto"]),
          )
        for emp in biblioteca.listar_emprestimos():
          d = emp.para_dict()
          ligacao.execute(
            "INSERT INTO emprestimos (codigo_item, id_leitor, "
            "data_emprestimo, data_devolucao) VALUES (?, ?, ?, ?)",
            (d["codigo_item"], d["id_leitor"],
            d["data_emprestimo"], d["data_devolucao"]),
          )
    finally:
      ligacao.close()
         
  def carregar(self):
    """
     Devolve uma Biblioteca com os dados da base de dados.
    """
    biblioteca = Biblioteca()
    ligacao = self.__ligar()
    try:
      for linha in ligacao.execute("SELECT * FROM itens"):
        biblioteca.registar_item(item_de_dict(dict(linha)))
      for linha in ligacao.execute("SELECT * FROM leitores"):
        biblioteca.registar_leitor(
          Leitor(linha["id_leitor"], linha["nome"], linha["contacto"] or "")
        )
      for linha in ligacao.execute("SELECT * FROM emprestimos ORDER BY id"):
        devolucao = linha["data_devolucao"]
        biblioteca.restaurar_emprestimo(
          linha["codigo_item"],
          linha["id_leitor"],
          date.fromisoformat(linha["data_emprestimo"]),
          date.fromisoformat(devolucao) if devolucao else None,
        )
    finally:
      ligacao.close()
    return biblioteca
        
      
  
