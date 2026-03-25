# 💰 Venda Service
# src/Application/Service/venda_service.py

from src.Infrastructure.Model.produto_model import Produto
from src.Infrastructure.Model.vendas_model import Venda
from src.config.data_base import db


class VendaService:

    @staticmethod
    def create_venda(produto_id, user_id, quantidade):
        produto = Produto.query.get(produto_id)

        if not produto:
            raise Exception("Produto não encontrado")

        if produto.quantidade < quantidade:
            raise Exception("Estoque insuficiente")

        produto.quantidade -= quantidade

        venda = Venda(
            produto_id=produto_id,
            user_id=user_id,
            quantidade=quantidade,
            preco_venda=produto.preco
        )

        db.session.add(venda)
        db.session.commit()

        return VendaService._to_dict(venda)

    @staticmethod
    def list_vendas():
        vendas = Venda.query.all()
        return [VendaService._to_dict(v) for v in vendas]

    @staticmethod
    def venda_detail(venda_id):
        venda = Venda.query.get(venda_id)

        if not venda:
            raise Exception("Venda não encontrada")

        return VendaService._to_dict(venda)

    @staticmethod
    def cancel_venda(venda_id):
        venda = Venda.query.get(venda_id)

        if not venda:
            raise Exception("Venda não encontrada")

        db.session.delete(venda)
        db.session.commit()

        return True

    @staticmethod
    def _to_dict(venda):
        return {
            "id": venda.id,
            "produto_id": venda.produto_id,
            "user_id": venda.user_id,
            "quantidade": venda.quantidade,
            "preco_venda": float(venda.preco_venda)
        }
    