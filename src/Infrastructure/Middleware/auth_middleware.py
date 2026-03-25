# # 📄 Exemplo de Middleware de autenticação

# # 📄 src/Infrastructure/Middleware/auth_middleware.py

# from functools import wraps
# from flask import request, jsonify
# from src.Infrastructure.Security.jwt_handler import decode_token


# def auth_required(f):

#     @wraps(f)
#     def decorated(*args, **kwargs):

#         auth_header = request.headers.get("Authorization")

#         if not auth_header:
#             return jsonify({"error": "Token não enviado"}), 401

#         try:
#             token = auth_header.split(" ")[1]
#             decode_token(token)

#         except Exception:
#             return jsonify({"error": "Token inválido"}), 401

#         return f(*args, **kwargs)

#     return decorated





# # 📄 src/Infrastructure/Middleware/auth_middleware.py

# from functools import wraps
# from flask import request, jsonify
# import jwt
# from src.Application.Service.usuario_service import UserService
# from src.config.settings import SECRET_KEY  # sua chave secreta
# from src.config import config

# def auth_required(f):
#     @wraps(f)
#     def decorated(*args, **kwargs):
#         token = None

#         # Pega o token do header Authorization
#         if "Authorization" in request.headers:
#             auth_header = request.headers["Authorization"]
#             parts = auth_header.split()
#             if len(parts) == 2 and parts[0].lower() == "bearer":
#                 token = parts[1]

#         if not token:
#             return jsonify({"error": "Token não enviado"}), 401

#         try:
#             data = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
#             current_user = UserService.get_user_by_id(data["user_id"])
#             if not current_user:
#                 return jsonify({"error": "Usuário não encontrado"}), 401
#         except jwt.ExpiredSignatureError:
#             return jsonify({"error": "Token expirado"}), 401
#         except jwt.InvalidTokenError:
#             return jsonify({"error": "Token inválido"}), 401

#         # Passa current_user como primeiro argumento para a função da rota
#         return f(current_user, *args, **kwargs)

#     return decorated






# 📄 src/Infrastructure/Middleware/auth_middleware.py

from functools import wraps
from flask import request, jsonify
import jwt
from src.Application.Service.usuario_service import UserService
from src.config.config import JWT_SECRET, JWT_ALGORITHM  # use seu config.py

def auth_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None

        # Pega o token do header Authorization
        if "Authorization" in request.headers:
            auth_header = request.headers["Authorization"]
            parts = auth_header.split()
            if len(parts) == 2 and parts[0].lower() == "bearer":
                token = parts[1]

        if not token:
            return jsonify({"error": "Token não enviado"}), 401

        try:
            data = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
            current_user = UserService.get_user_by_id(data["user_id"])
            if not current_user:
                return jsonify({"error": "Usuário não encontrado"}), 401
        except jwt.ExpiredSignatureError:
            return jsonify({"error": "Token expirado"}), 401
        except jwt.InvalidTokenError:
            return jsonify({"error": "Token inválido"}), 401

        # Passa current_user para a rota
        return f(current_user, *args, **kwargs)

    return decorated