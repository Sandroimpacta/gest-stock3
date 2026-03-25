# 3️⃣ Rotas de autenticação

# 📄 src/routes/auth_routes.py

from flask import Blueprint
from src.Application.Controllers.auth_controller import AuthController

auth_routes = Blueprint("auth", __name__)

@auth_routes.route("/api/auth/login", methods=["POST"])
def login():
    return AuthController.login()


@auth_routes.route("/api/refresh", methods=["POST"])
def refresh():
    return AuthController.refresh()


