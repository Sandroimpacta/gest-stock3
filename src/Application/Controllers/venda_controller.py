# 💰 Controller Venda
# src/Application/controllers/venda_controller.py

# 📄 src/Application/controllers/venda_controller.py
from flask import request, jsonify
from src.Application.Service.venda_service import VendaService


class VendaController:

    @staticmethod
    def create_venda():
        try:
            data = request.get_json()

            produto_id = data.get("product_id")
            quantidade = data.get("quantity")

            venda = VendaService.create_venda(produto_id, quantidade)

            return jsonify({
                "message": "Venda criada com sucesso",
                "sale": venda
            }), 201

        except Exception as e:
            return jsonify({"error": str(e)}), 400


    @staticmethod
    def list_vendas():
        try:
            vendas = VendaService.list_vendas()

            return jsonify({
                "vendas": vendas
            }), 200

        except Exception as e:
            return jsonify({"error": str(e)}), 400


    @staticmethod
    def venda_detail(id):
        try:
            venda = VendaService.venda_detail(id)

            return jsonify({
                "sale": venda
            }), 200

        except Exception as e:
            return jsonify({"error": str(e)}), 404


    @staticmethod
    def cancel_venda(id):
        try:
            VendaService.cancel_venda(id)

            return jsonify({
                "message": "Venda cancelada com sucesso"
            }), 200

        except Exception as e:
            return jsonify({"error": str(e)}), 400