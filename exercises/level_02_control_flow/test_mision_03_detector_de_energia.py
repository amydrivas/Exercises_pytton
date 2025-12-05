from mision_03_detector_de_energia import AnalizadorDeEnergia

def test_analizador():
    analizador = AnalizadorDeEnergia()
    
    # Test filtrado
    lecturas_mixtas = [10, -5, 0, 20, -1]
    resultado = analizador.analizar_sensores(lecturas_mixtas)
    assert resultado == [10, 20], "Debe filtrar negativos y ceros"
    
    # Test lista vacía o inválida
    assert analizador.analizar_sensores([-1, 0]) == [], "Debe retornar lista vacía si no hay válidos"
    
    # Test promedio
    assert analizador.promedio_energia([10, 20]) == 15, "El promedio de 10 y 20 debe ser 15"
    assert analizador.promedio_energia([-5, 0]) == 0, "El promedio sin lecturas válidas debe ser 0"
