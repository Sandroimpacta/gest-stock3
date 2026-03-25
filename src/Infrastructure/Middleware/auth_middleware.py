# 📄 Exemplo de Middleware de autenticação

# 📄 src/Infrastructure/Middleware/auth_middleware.py

from functools import wraps
from flask import request, jsonify
from src.Infrastructure.Security.jwt_handler import decode_token


def auth_required(f):

    @wraps(f)
    def decorated(*args, **kwargs):

        auth_header = request.headers.get("Authorization")

        if not auth_header:
            return jsonify({"error": "Token não enviado"}), 401

        try:
            token = auth_header.split(" ")[1]
            decode_token(token)

        except Exception:
            return jsonify({"error": "Token inválido"}), 401

        return f(*args, **kwargs)

    return decorated