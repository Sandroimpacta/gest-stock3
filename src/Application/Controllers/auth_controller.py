# 4️⃣ Criar AuthController
# 📄 src/Application/Controllers/auth_controller.py

from flask import request, jsonify
from src.Application.Service.auth_service import AuthService

class AuthController:

    @staticmethod
    def refresh():

        refresh_token = request.json.get("refresh_token")

        tokens = AuthService.refresh_token(refresh_token)

        return jsonify(tokens)