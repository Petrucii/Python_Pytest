
def pode_dirigir(idade):
    if idade >= 18:
        return True
    else:
        return False

def test_pode_dirigir_maior_de_idade():
    # Arrange
    idade = 20
    # Act
    resultado = pode_dirigir(idade)
    # Assert
    assert resultado == True

def test_nao_pode_dirigir_menor_de_idade():
    # Arrange
    idade = 16
    # Act
    resultado = pode_dirigir(idade)
    # Assert
    assert resultado == False


