# 📄 src/routes/sale_routes.py

from flask import Blueprint
from src.Application.Controllers.venda_controller import VendaController
from src.Infrastructure.Middleware.auth_middleware import auth_required


venda_routes = Blueprint("vendas", __name__)


# =========================
# CRIAR VENDA
# =========================
@venda_routes.route("/api/vendas", methods=["POST"])
@auth_required
def create_venda(current_user):
    return VendaController.create_venda(current_user)


# =========================
# LISTAR VENDAS
# =========================
@venda_routes.route("/api/vendas", methods=["GET"])
@auth_required
def list_vendas(current_user):
    return VendaController.list_vendas(current_user)


# =========================
# DETALHE DA VENDA
# =========================
@venda_routes.route("/api/vendas/<int:id>", methods=["GET"])
@auth_required
def venda_detail(current_user, id):
    return VendaController.venda_detail(current_user, id)


# =========================
# CANCELAR VENDA
# =========================
@venda_routes.route("/api/vendas/<int:id>/cancelar", methods=["PATCH"])
@auth_required
def cancel_venda(current_user, id):
    return VendaController.cancel_venda(current_user, id)