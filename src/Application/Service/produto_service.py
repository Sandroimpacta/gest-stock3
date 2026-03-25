# # 📦 Produto Service
# # src/Application/Service/produto_service.py

# from src.Infrastructure.Model.produto_model import Produto
# from src.config.data_base import db


# class ProdutoService:

#     @staticmethod
#     def create_produto(user_id, nome, preco, quantidade, imagem):

#         produto = Produto(
#             user_id=user_id,
#             nome=nome,
#             preco=preco,
#             quantidade=quantidade,
#             imagem=imagem
#         )

#         db.session.add(produto)
#         db.session.commit()

#         return produto


#     @staticmethod
#     def list_produtos(user_id):

#         return Produto.query.filter_by(
#             user_id=user_id
#         ).all()










from src.Infrastructure.Model.produto_model import Produto
from src.config.data_base import db

class ProdutoService:

    @staticmethod
    def create_produto(user_id, nome, preco, quantidade, imagem):
        produto = Produto(
            user_id=user_id,
            nome=nome,
            preco=preco,
            quantidade=quantidade,
            imagem=imagem
        )
        db.session.add(produto)
        db.session.commit()
        return produto

    @staticmethod
    def list_produtos(user_id):
        return Produto.query.filter_by(user_id=user_id).all()

    @staticmethod
    def produto_detail(id):
        return Produto.query.get(id)

    @staticmethod
    def update_produto(id, nome, preco, quantidade, imagem):
        produto = Produto.query.get(id)
        if not produto:
            raise ValueError("Produto não encontrado")
        produto.nome = nome
        produto.preco = preco
        produto.quantidade = quantidade
        produto.imagem = imagem
        db.session.commit()
        return produto

    @staticmethod
    def disable_produto(id):
        produto = Produto.query.get(id)
        if not produto:
            raise ValueError("Produto não encontrado")
        produto.status = "INATIVO"
        db.session.commit()