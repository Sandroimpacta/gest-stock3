# # # 4️⃣ Criar AuthController
# # # 📄 src/Application/Controllers/auth_controller.py


# # # src/Application/Controllers/auth_controller.py

# # from flask import request, jsonify
# # from src.Application.Service.usuario_service import UserService

# # class AuthController:
# #     @staticmethod
# #     def login():
# #         data = request.get_json()
# #         email = data.get("email")
# #         password = data.get("password")

# #         if not email or not password:
# #             return jsonify({"message": "Email e senha são obrigatórios"}), 400

# #         # Chama o serviço de usuário para login
# #         result = UserService.login_user(email, password)

# #         if result is None:
# #             return jsonify({"message": "Usuário não encontrado"}), 404
# #         elif result is False:
# #             return jsonify({"message": "Senha incorreta"}), 401

# #         # Login bem-sucedido
# #         return jsonify({
# #             "message": "Login realizado com sucesso!",
# #             "usuario": {
# #                 "id": result.id,
# #                 "name": result.name,
# #                 "email": result.email,
# #                 "celular": result.celular,
# #                 "status": result.status
# #             }
# #         }), 200





# # src/Application/Controllers/auth_controller.py

# from flask import request, jsonify
# import jwt
# import datetime

# from src.Application.Service.usuario_service import UserService
# from src.config.config import JWT_SECRET, JWT_ALGORITHM, JWT_EXP_DELTA_SECONDS

# class AuthController:
#     @staticmethod
#     def login():
#         data = request.get_json()
#         email = data.get("email")
#         password = data.get("password")

#         if not email or not password:
#             return jsonify({"message": "Email e senha são obrigatórios"}), 400

#         # Chama o serviço de usuário para login
#         result = UserService.login_user(email, password)

#         if result is None:
#             return jsonify({"message": "Usuário não encontrado"}), 404
#         elif result is False:
#             return jsonify({"message": "Senha incorreta"}), 401

#         # 🔑 Gera o JWT
#         payload = {
#             "user_id": result.id,
#             "exp": datetime.datetime.utcnow() + datetime.timedelta(seconds=JWT_EXP_DELTA_SECONDS)
#         }
#         token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)

#         # Retorna dados do usuário + token
#         return jsonify({
#             "message": "Login realizado com sucesso!",
#             "usuario": {
#                 "id": result.id,
#                 "name": result.name,
#                 "email": result.email,
#                 "celular": result.celular,
#                 "status": result.status
#             },
#             "token": token
#         }), 200







# src/Application/Controllers/auth_controller.py
from flask import request, jsonify
import jwt
import datetime
from src.Application.Service.usuario_service import UserService
from src.config.config import (
    JWT_SECRET, JWT_ALGORITHM, 
    JWT_EXP_DELTA_SECONDS, JWT_REFRESH_EXP_DELTA_SECONDS
)

class AuthController:
    @staticmethod
    def login():
        data = request.get_json()
        email = data.get("email")
        password = data.get("password")

        if not email or not password:
            return jsonify({"message": "Email e senha são obrigatórios"}), 400

        result = UserService.login_user(email, password)
        if result is None:
            return jsonify({"message": "Usuário não encontrado"}), 404
        elif result is False:
            return jsonify({"message": "Senha incorreta"}), 401

        # 🔑 Token de acesso
        access_payload = {
            "user_id": result.id,
            "exp": datetime.datetime.utcnow() + datetime.timedelta(seconds=JWT_EXP_DELTA_SECONDS)
        }
        access_token = jwt.encode(access_payload, JWT_SECRET, algorithm=JWT_ALGORITHM)

        # 🔑 Refresh token
        refresh_payload = {
            "user_id": result.id,
            "exp": datetime.datetime.utcnow() + datetime.timedelta(seconds=JWT_REFRESH_EXP_DELTA_SECONDS)
        }
        refresh_token = jwt.encode(refresh_payload, JWT_SECRET, algorithm=JWT_ALGORITHM)

        return jsonify({
            "message": "Login realizado com sucesso!",
            "usuario": {
                "id": result.id,
                "name": result.name,
                "email": result.email,
                "celular": result.celular,
                "status": result.status
            },
            "access_token": access_token,
            "refresh_token": refresh_token
        }), 200