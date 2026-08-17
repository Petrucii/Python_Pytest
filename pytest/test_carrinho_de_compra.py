import pytest


class CarrinhoDeCompras:
    """Gerencia uma lista de itens de um carrinho de compras."""

    def __init__(self):
        self.itens = []

    def adicionar_item(self, item):
        self.itens.append(item)

    def remover_item(self, item):
        if item not in self.itens:
            raise ValueError("Item não encontrado")
        self.itens.remove(item)

    def listar_itens(self):
        return self.itens


def test_adicionar_item():
    # Arrange
    carrinho = CarrinhoDeCompras()
    item = "Camiseta"
    # Act
    carrinho.adicionar_item(item)
    # Assert
    assert item in carrinho.listar_itens()


def test_remover_item():
    # Arrange
    carrinho = CarrinhoDeCompras()
    item = "Camiseta"
    carrinho.adicionar_item(item)
    # Act
    carrinho.remover_item(item)
    # Assert
    assert item not in carrinho.listar_itens()


def test_remover_item_inexistente_levanta_erro():
    # Arrange
    carrinho = CarrinhoDeCompras()
    item = "Camiseta"
    # Act / Assert
    with pytest.raises(ValueError):
        carrinho.remover_item(item)