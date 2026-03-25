# # 2️⃣ Rotas de produtos

# # # 📄 src/routes/product_routes.py

# # from flask import Blueprint
# # from src.Application.Controllers.produto_controller import ProdutoController
# # from src.Infrastructure.Middleware.auth_middleware import auth_required

# # produto_routes = Blueprint("products", __name__)


# # @produto_routes.route("/api/produtos", methods=["GET"])
# # @auth_required
# # def list_products():
# #     return ProdutoController.list_products()


# # @produto_routes.route("/api/produtos", methods=["POST"])
# # @auth_required
# # def create_product():
# #     return ProdutoController.create_product()


# # @produto_routes.route("/api/produtos/<int:id>", methods=["GET"])
# # @auth_required
# # def product_detail(id):
# #     return ProdutoController.product_detail(id)


# # @produto_routes.route("/api/produtos/<int:id>", methods=["PUT"])
# # @auth_required
# # def update_product(id):
# #     return ProdutoController.update_product(id)


# # @produto_routes.route("/api/produtos/<int:id>/inativado", methods=["PATCH"])
# # @auth_required
# # def disable_product(id):
# #     return ProdutoController.disable_product(id)





# # # 📄 src/routes/produto_routes.py

# # from flask import Blueprint
# # from src.Application.Controllers.produto_controller import ProdutoController
# # from src.Application.Controllers.decorators import token_required  # JWT decorator

# # produto_routes = Blueprint("produtos", __name__)

# # # ========================
# # # ROTAS DE PRODUTOS
# # # ========================

# # # Listar todos os produtos
# # @produto_routes.route("", methods=["GET"])
# # @token_required
# # def list_products(current_user):
# #     return ProdutoController.list_produtos(current_user)

# # # Criar um novo produto
# # @produto_routes.route("", methods=["POST"])
# # @token_required
# # def create_product(current_user):
# #     return ProdutoController.create_produto(current_user)

# # # Detalhes de um produto
# # @produto_routes.route("/<int:id>", methods=["GET"])
# # @token_required
# # def product_detail(current_user, id):
# #     return ProdutoController.produto_detail(current_user, id)

# # # Atualizar um produto
# # @produto_routes.route("/<int:id>", methods=["PUT"])
# # @token_required
# # def update_product(current_user, id):
# #     return ProdutoController.update_produto(current_user, id)

# # # Inativar um produto
# # @produto_routes.route("/<int:id>/inativado", methods=["PATCH"])
# # @token_required
# # def disable_product(current_user, id):
# #     return ProdutoController.disable_produto(current_user, id)





# # ========================================



# # 📄 src/routes/product_routes.py

# from flask import Blueprint
# from src.Application.Controllers.produto_controller import ProdutoController
# from src.Infrastructure.Middleware.auth_middleware import auth_required

# produto_routes = Blueprint("products", __name__)

# # ========================
# # ROTAS DE PRODUTOS
# # ========================

# @produto_routes.route("/api/produtos", methods=["GET"])
# @auth_required
# def list_products(current_user):
#     return ProdutoController.list_produtos(current_user)


# @produto_routes.route("/api/produtos", methods=["POST"])
# @auth_required
# def create_product(current_user):
#     return ProdutoController.create_produto(current_user)


# @produto_routes.route("/api/produtos/<int:id>", methods=["GET"])
# @auth_required
# def product_detail(current_user, id):
#     return ProdutoController.produto_detail(current_user, id)


# @produto_routes.route("/api/produtos/<int:id>", methods=["PUT"])
# @auth_required
# def update_product(current_user, id):
#     return ProdutoController.update_produto(current_user, id)


# @produto_routes.route("/api/produtos/<int:id>/inativado", methods=["PATCH"])
# @auth_required
# def disable_product(current_user, id):
#     return ProdutoController.disable_produto(current_user, id)














# 📄 src/routes/produto_routes.py

from flask import Blueprint
from src.Application.Controllers.produto_controller import ProdutoController
from src.Infrastructure.Middleware.auth_middleware import auth_required

produto_routes = Blueprint("products", __name__)

# ========================
# ROTAS DE PRODUTOS
# ========================

@produto_routes.route("/api/produtos", methods=["GET"])
@auth_required
def list_products(current_user):
    return ProdutoController.list_produtos(current_user)


@produto_routes.route("/api/produtos", methods=["POST"])
@auth_required
def create_product(current_user):
    return ProdutoController.create_produto(current_user)


@produto_routes.route("/api/produtos/<int:id>", methods=["GET"])
@auth_required
def product_detail(current_user, id):
    return ProdutoController.produto_detail(current_user, id)


@produto_routes.route("/api/produtos/<int:id>", methods=["PUT"])
@auth_required
def update_product(current_user, id):
    return ProdutoController.update_produto(current_user, id)


@produto_routes.route("/api/produtos/<int:id>/inativado", methods=["PATCH"])
@auth_required
def disable_product(current_user, id):
    return ProdutoController.disable_produto(current_user, id)