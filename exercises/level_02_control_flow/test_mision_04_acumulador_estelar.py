from mision_04_acumulador_estelar import SistemaNavegacion

def test_navegacion():
    nav = SistemaNavegacion()
    
    # Test cálculo normal
    assert nav.calcular_energia_salto(3) == 6, "Suma hasta 3 debe ser 6"
    assert nav.calcular_energia_salto(5) == 15, "Suma hasta 5 debe ser 15"
    
    # Test sobrecarga
    assert nav.calcular_energia_salto(11) == -1, "Más de 10 estrellas debe retornar -1"
    
    # Test verificación
    assert nav.verificar_ruta(5) == "Ruta Segura: 15 unidades", "Mensaje de ruta segura incorrecto"
    assert nav.verificar_ruta(12) == "Ruta Peligrosa", "Mensaje de ruta peligrosa incorrecto"
