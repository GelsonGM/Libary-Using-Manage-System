import json
from dominio.leitor import Leitor
from persistencia.fabrica_itens import item_de_dict

from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from dominio.excecoes import (
    ItemIndisponivelException,
    ItemNaoEncontradoException,
    LeitorNaoEncontradoException,
)
from .servico import biblioteca, repositorio

from django.http import JsonResponse
from .servico import biblioteca


def erro(mensagem, estado):
  """
   Resposta de erro uniforme: {"erro": "..."} com o código HTTP certo ou indicado.
  """
  return JsonResponse({"erro": mensagem}, status=estado)

def ler_json(request):
  """
   Lê o corpo do pedido como JSON. Lança ValueError se for inválido.
  """
  try:
    return json.loads(request.body)
  except json.JSONDecodeError:
    raise ValueError("O corpo do pedido não é um JSON válido.")
  
# A view de emprestar
  
@csrf_exempt
@require_POST
def emprestar(request):
  """
   POST: empresta um item. Devolve 201, ou 409 (item emprestado), 404 (não existe) ou 400 (dados inválidos).
  """
  try:
    dados = ler_json(request)
    emprestimo = biblioteca.emprestar(dados["codigo_item"], dados["id_leitor"])
    repositorio.guardar(biblioteca)
  except ItemIndisponivelException as e:
    return erro(str(e), 409)
  except (ItemNaoEncontradoException, LeitorNaoEncontradoException) as e:
    return erro(str(e), 404)
  except KeyError as e:
    return erro(f"Falta o campo {e}.", 400)
  except ValueError as e:
    return erro(str(e), 400)
  return JsonResponse(emprestimo.para_dict(), status=201)

@csrf_exempt
@require_POST
def devolver(request):
    try:
        dados = ler_json(request)
        emprestimo = biblioteca.devolver(dados["codigo_item"])
        repositorio.guardar(biblioteca)
    except KeyError as e:
        return erro(f"Falta o campo {e}.", 400)
    except ValueError as e:
        # inclui "não há nenhum empréstimo em aberto para este item"
        return erro(str(e), 400)
    return JsonResponse(emprestimo.para_dict(), status=200)

def listar_atrasados(request):
    atrasados = biblioteca.listar_atrasados()
    dados = [
        {
            "titulo": e.item.titulo,
            "leitor": e.leitor.nome,
            "data_prevista": str(e.data_prevista),
            "dias_atraso": e.dias_atraso(),
        }
        for e in atrasados
    ]
    return JsonResponse({"atrasados": dados})

def listar_itens(request):
  # 1. Lê o parâmetro opcional ?q=
  termo = request.GET.get("q", "").strip()
  
  # 2. Com texto pesquisa, sem texto lista tudo
  if termo:
    itens = biblioteca.pesquisar_itens(termo)
  else:
    itens = biblioteca.listar_itens()
    
  #. Lista de dicionário chamando o para_dict() de cada item
  dados = [item.para_dict() for item in itens]
    
  return JsonResponse({"itens": dados})

@csrf_exempt
@require_POST
def registar_item(request):
  try:
    dados = ler_json(request)
    item = item_de_dict(dados)         # O campo "tipo" escolhe a subclasse
    biblioteca.registar_item(item)
    repositorio.guardar(biblioteca)
  except KeyError as e:
    return erro("falta o campo {e}.", 400)
  except ValueError as e:             # Código repetido, título vazio, duração invalidada...
    return erro(str(e), 400)
  return JsonResponse(item.para_dict(), status=201)

@csrf_exempt
@require_POST
def registar_leitor(request):
  try:
    dados = ler_json(request)
    leitor = Leitor(dados["id_leitor"], dados["nome"], dados.get("contacto", ""))
    biblioteca.registar_leitor(leitor)
    repositorio.guardar(biblioteca)
  except KeyError as e:
    return erro(f"Falta o campo {e}.", 400)
  except ValueError as e:
    return erro(str(e), 400)
  return JsonResponse(leitor.para_dict(), status=201)

def listar_leitores(request):
  dados = [leitor.para_dict() for leitor in biblioteca.listar_leitores()]
  return JsonResponse({"leitores": dados})

def listar_emprestimos_abertos(request):
    dados = [
        {
            "titulo": e.item.titulo,
            "tipo": e.item.para_dict()["tipo"],
            "leitor": e.leitor.nome,
            "data_emprestimo": str(e.data_emprestimo),
            "data_prevista": str(e.data_prevista),
            "em_atraso": e.esta_atrasado(),
        }
        for e in biblioteca.listar_emprestimos()
        if e.esta_em_aberto()
    ]
    return JsonResponse({"emprestimos": dados})

