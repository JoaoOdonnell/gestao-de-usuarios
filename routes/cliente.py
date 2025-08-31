from flask import Blueprint, render_template
from database.cliente import CLIENTES
cliente_route = Blueprint('cliente', __name__)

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


# listar os clientes
@cliente_route.route('/')
def lista_clientes():
    return render_template('lista_clientes.html', clientes=CLIENTES)


# obter cliente específico
@cliente_route.route('/', methods=['POST'])
def inserir_cliente(cliente_id):
    pass


# formulário para cadastrar um cliente
@cliente_route.route('/new')
def form_cliente():
    return render_template('form_cliente.html')


# obter os dados de um cliente
@cliente_route.route('/<int:cliente_id>')
def detalhe_cliente(cliente_id):
    return render_template('detalhe_cliente.html')


# renderizar um formulário para editar um cliente
@cliente_route.route('/<int:cliente_id>/edit')
def form_edit_cliente(cliente_id):
    return render_template('form_edit_cliente.html')


# atualizar os dados do cliente
@cliente_route.route('/<int:cliente_id>/update', methods=['PUT'])
def update_cliente(cliente_id):
    pass


# deleta o registro do usuário
@cliente_route.route('/<int:cliente_id>/delete', methods=['DELETE'])
def deletar_cliente(cliente_id):
    pass
