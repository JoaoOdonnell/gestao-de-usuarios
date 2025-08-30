from flask import Blueprint

cliente_route = Blueprint('cleinte', __name__)

"""
Rota CLientes
    - /clientes/ (GET) - Listar os clientes
    - /clientes/ (POST) - insterir o cliente no servidor
    - /clientes/new (GET) - renderizar o formulário para criar um cliente
    - /cliente/<id>/ (GET) - obter os dados de um cliente
    - /cliente/<id>/edit (GET) - renderizar um formulário para editar um cliente
    - /cliente/<id>/update (PUT) - atualizar os dados do cliente
    - /cliente/<id>delete (DELETE) - deleta o registro do usuário
"""


@cliente_route.route('/')
def lista_clientes():
    pass


# obter cliente específico
@cliente_route.route('/', methods=['POST'])
def inserir_cliente(cliente_id):
    pass
