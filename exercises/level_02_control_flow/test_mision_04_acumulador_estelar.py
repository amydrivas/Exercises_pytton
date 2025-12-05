from mision_04_acumulador_estelar import suma_hasta

def test_suma_hasta():
    assert suma_hasta(1) == 1, "Error: Suma hasta 1 debe ser 1"
    assert suma_hasta(3) == 6, "Error: Suma hasta 3 debe ser 6 (1+2+3)"
    assert suma_hasta(5) == 15, "Error: Suma hasta 5 debe ser 15"
    assert suma_hasta(0) == 0, "Error: Si no hay estrellas (0), la energía es 0"
