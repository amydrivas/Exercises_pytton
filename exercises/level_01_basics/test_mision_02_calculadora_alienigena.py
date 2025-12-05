from mision_02_calculadora_alienigena import sumar

def test_sumar():
    assert sumar(1, 1) == 2, "Error en el cálculo: 1 + 1 debe ser 2"
    assert sumar(10, 5) == 15, "Error en el cálculo: 10 + 5 debe ser 15"
    assert sumar(-1, 1) == 0, "Error en el cálculo: -1 + 1 debe ser 0"
