from mision_02_calculadora_alienigena import CalculadoraAlien

def test_calculadora_alien():
    calc = CalculadoraAlien()
    
    # Test Memoria Inicial
    assert calc.obtener_memoria() == 0, "La memoria inicial debe ser 0"
    
    # Test Suma
    resultado = calc.sumar(5, 3)
    assert resultado == 8, "5 + 3 debe ser 8"
    assert calc.obtener_memoria() == 8, "La memoria debe actualizarse tras la suma"
    
    # Test Resta
    resultado = calc.restar(10, 4)
    assert resultado == 6, "10 - 4 debe ser 6"
    assert calc.obtener_memoria() == 6, "La memoria debe actualizarse tras la resta"
    
    # Test Persistencia
    calc.sumar(1, 1)
    assert calc.obtener_memoria() == 2, "La memoria debe tener el último resultado (2)"
