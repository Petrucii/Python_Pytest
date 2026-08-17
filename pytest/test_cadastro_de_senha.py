import pytest


def cadastrar_senha(senha):
    """Cadastra uma senha, desde que ela tenha pelo menos 8 caracteres.

    Regra de negócio: senhas com menos de 8 caracteres não são aceitas.
    """
    if len(senha) < 8:
        raise ValueError("Senha muito curta")

    return senha


def test_cadastro_senha_valida():
    # Arrange
    senha = "1234567890"  # 10 caracteres
    # Act
    resultado = cadastrar_senha(senha)
    # Assert
    assert resultado == senha


def test_cadastro_senha_curta_levanta_erro():
    # Arrange
    senha = "123"
    # Act / Assert
    with pytest.raises(ValueError):
        cadastrar_senha(senha)


def test_cadastro_senha_curta_mensagem_erro():
    # Arrange
    senha = "123"
    # Act
    with pytest.raises(ValueError) as exc_info:
        cadastrar_senha(senha)
    # Assert
    assert str(exc_info.value) == "Senha muito curta"