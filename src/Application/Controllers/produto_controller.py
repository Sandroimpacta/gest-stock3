# 📦 Controller Produto
# Controller adaptado para Flask
# 📄 src/Application/controllers/produto_controller.py



from flask import request, jsonify
from src.Application.Service.produto_service import ProdutoService


class ProdutoController:

    @staticmethod
    def create_produto():
        try:
            data = request.get_json()

            nome = data.get("nome")
            preco = data.get("preco")
            quantidade = data.get("quantidade")

            produto = ProdutoService.create_produto(nome, preco, quantidade)

            return jsonify({
                "message": "Produto criado com sucesso",
                "product": produto
            }), 201

        except Exception as e:
            return jsonify({"error": str(e)}), 400


    @staticmethod
    def list_produtos():
        try:
            produtos = ProdutoService.list_produtos()

            return jsonify({
                "produtos": produtos
            }), 200

        except Exception as e:
            return jsonify({"error": str(e)}), 400


    @staticmethod
    def produto_detail(id):
        try:
            produto = ProdutoService.produto_detail(id)

            return jsonify({
                "produto": produto
            }), 200

        except Exception as e:
            return jsonify({"error": str(e)}), 404


    @staticmethod
    def update_produto(id):
        try:
            data = request.get_json()

            nome = data.get("nome")
            preco = data.get("preco")
            quantidade = data.get("quantidade")

            produto = ProdutoService.update_produto(id, nome, preco, quantidade)

            return jsonify({
                "message": "Produto atualizado",
                "product": produto
            }), 200

        except Exception as e:
            return jsonify({"error": str(e)}), 400


    @staticmethod
    def disable_produto(id):
        try:
            ProdutoService.disable_produto(id)

            return jsonify({
                "message": "Produto inativado"
            }), 200

        except Exception as e:
            return jsonify({"error": str(e)}), 400
        
