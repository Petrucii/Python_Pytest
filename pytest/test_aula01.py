def soma(a, b):
    return a + b

def test_soma():

    # AAA
    # arrange
    num1 = 5
    num2 = 5
    resultado_esperado = 10

    # act
    resultado_real = soma(num1, num2)

    # assert
    assert resultado_real == resultado_esperado
