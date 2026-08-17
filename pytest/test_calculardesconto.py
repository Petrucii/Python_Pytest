import pytest


def calcular_desconto(valor, percentual):
    """Retorna o valor final do produto com desconto aplicado.

    Regra de negócio: o desconto máximo permitido é de 50%.
    """
    if percentual > 50:
        percentual = 50

    valor_a_tirar = (valor * percentual) / 100
    valor_final = valor - valor_a_tirar
    return valor_final


def test_desconto_comum():
    # Arrange
    valor = 100
    percentual = 10
    valor_esperado = 90
    # Act
    resultado = calcular_desconto(valor, percentual)
    # Assert
    assert resultado == valor_esperado


def test_desconto_maior_que_50():
    # Arrange
    valor = 100
    percentual = 70
    valor_esperado = 50
    # Act
    resultado = calcular_desconto(valor, percentual)
    # Assert
    assert resultado == valor_esperado


def test_desconto_com_dizima():
    # Arrange
    valor = 10.50
    percentual = 15
    valor_esperado = 8.925
    # Act
    resultado = calcular_desconto(valor, percentual)
    # Assert
    assert resultado == pytest.approx(valor_esperado)