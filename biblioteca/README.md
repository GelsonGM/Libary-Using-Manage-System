# Sistema de Biblioteca (POO em Python)

Projecto da unidade curricular de Programação. Programa para registar livros, revistas, DVDs, leitores e empréstimos de uma pequena biblioteca, com três interfaces sobre o mesmo núcleo: menu em consola, API Django e interface web em React.

**Autor:** Gelson Ferreira Manuel Capuli

## Funcionalidades

- Registo e pesquisa de livros, revistas e DVDs
- Registo de leitores
- Empréstimos e devoluções, com prazo de devolução por tipo (polimorfismo):
  - Livro: 30 dias
  - Revista: 10 dias
  - DVD: 10 dias
- Excepção própria ao emprestar um item já emprestado (`ItemIndisponivelException`)
- Lista de empréstimos em atraso
- Dados guardados em JSON ou em SQLite
- Interface web com dashboard, catálogo, empréstimos, devoluções, atrasos e formulários de registo

## Conceitos de POO aplicados

| Conceito | Onde está |
|---|---|
| Classes e objectos | `dominio/` |
| Encapsulamento | atributos privados (`__`), `@property` e validação nos setters |
| Herança e abstracção | `ItemBiblioteca` (classe abstracta) com `Livro`, `Revista` e `DVD` |
| Polimorfismo | `prazo_devolucao()` chamado sobre itens de tipos diferentes |
| Associação, agregação e composição | `Emprestimo` liga item e leitor; `Biblioteca` agrega itens e leitores |
| Colecções | dicionários e lista dentro da `Biblioteca` |
| Excepções próprias | `dominio/excecoes.py` |

## Arquitectura

```
React (web/)  --HTTP/JSON-->  Django (api/)  -->  Núcleo (dominio/)  -->  Repositório (persistencia/)
Menu em consola (menu/) ----------------------->  Núcleo (dominio/)  -->  Repositório (persistencia/)
```

O núcleo não depende de nenhuma interface: o menu e a API só chamam a classe `Biblioteca`. Os repositórios JSON e SQLite têm os mesmos métodos (`guardar` e `carregar`), por isso trocar de um para o outro é mudar uma linha.

## Estrutura do projecto

```
biblioteca/
├── main.py                  ponto de entrada do menu em consola
├── manage.py                Django
├── config/                  configuração do Django
├── api/                     API (views, urls e serviço)
├── dominio/                 classes do domínio e excepções
├── menu/                    menu em consola
├── persistencia/            repositórios JSON e SQLite
├── web/                     interface React (Vite)
├── dados/                   base de dados e ficheiros de dados (fora do Git)
└── docs/                    diagramas UML
```

## Requisitos

- Python 3.12 ou superior
- Node.js 20 ou superior (só para a interface web)

## Como executar

### 1. Menu em consola

```
python main.py
```

### 2. Interface web

Usa dois terminais, na pasta do projecto.

**Terminal 1: API Django**

```
python3 -m venv .venv
source .venv/bin/activate
pip install django django-cors-headers
python manage.py runserver
```

**Terminal 2: interface React**

```
cd web
npm install
npm run dev
```

Abre `http://localhost:5173` no navegador (usa `localhost`, não `127.0.0.1`).

> Nota: usa apenas uma interface de cada vez sobre os mesmos dados (a consola ou a web). Cada uma carrega a sua cópia em memória e grava no mesmo ficheiro, por isso a última a gravar sobrepõe as alterações da outra.

## Endpoints da API

| Método | Endereço | Descrição |
|---|---|---|
| GET | `/api/itens/?q=` | Lista itens (com pesquisa opcional) |
| POST | `/api/itens/novo/` | Regista um livro, revista ou DVD |
| GET | `/api/leitores/` | Lista leitores |
| POST | `/api/leitores/novo/` | Regista um leitor |
| POST | `/api/emprestimos/` | Empresta um item a um leitor |
| GET | `/api/emprestimos/abertos/` | Lista empréstimos em aberto |
| POST | `/api/devolucoes/` | Regista a devolução de um item |
| GET | `/api/atrasos/` | Lista empréstimos em atraso |

Os erros do domínio são devolvidos como `{"erro": "mensagem"}` com o código HTTP adequado: 400 (dados inválidos), 404 (não encontrado) e 409 (item já emprestado).

## Testes

```
python testes_dominio.py
```

## Documentação

O diagrama de classes UML está em `docs/` (`.drawio` e `.png`).
