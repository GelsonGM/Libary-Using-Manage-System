from django.urls import path
from . import views


urlpatterns = [
    path("itens/", views.listar_itens),
    path("emprestimos/", views.emprestar),
    path("devolucoes/", views.devolver),
    path("atrasos/", views.listar_atrasados),
    path("itens/novo/", views.registar_item),
    path("leitores/", views.listar_leitores),
    path("leitores/novo/", views.registar_leitor),
    path("emprestimos/abertos/", views.listar_emprestimos_abertos),
]
