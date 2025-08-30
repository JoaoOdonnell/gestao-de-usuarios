from flask import Blueprint

cliente_route = Blueprint('cleinte', __name__)


@cliente_route.route('/')
def lista_clientes():
    pass


#obter cliente específico
@cliente_route.route('/<int:"cliente_id>')
def obter_cliente(cliente_id):
    pass
