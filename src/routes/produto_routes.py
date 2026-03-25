# 2️⃣ Rotas de produtos

# 📄 src/routes/product_routes.py

from flask import Blueprint
from src.Application.Controllers.produto_controller import ProdutoController
from src.Infrastructure.Middleware.auth_middleware import auth_required

produto_routes = Blueprint("products", __name__)


@produto_routes.route("/api/produtos", methods=["GET"])
@auth_required
def list_products():
    return ProdutoController.list_products()


@produto_routes.route("/api/produtos", methods=["POST"])
@auth_required
def create_product():
    return ProdutoController.create_product()


@produto_routes.route("/api/produtos/<int:id>", methods=["GET"])
@auth_required
def product_detail(id):
    return ProdutoController.product_detail(id)


@produto_routes.route("/api/produtos/<int:id>", methods=["PUT"])
@auth_required
def update_product(id):
    return ProdutoController.update_product(id)


@produto_routes.route("/api/produtos/<int:id>/inativado", methods=["PATCH"])
@auth_required
def disable_product(id):
    return ProdutoController.disable_product(id)