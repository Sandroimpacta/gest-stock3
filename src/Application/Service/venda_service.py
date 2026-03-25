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
            return {"erro": "Produto Esgotado"}

        if produto.quantidade < quantidade:
            return {"erro": "Estoque insuficiente"}

        produto.quantidade -= quantidade

        venda = Venda(
            produto_id=produto_id,
            user_id=user_id,
            quantidade=quantidade,
            preco_venda=produto.preco
        )

        db.session.add(venda)

        db.session.commit()

        return venda