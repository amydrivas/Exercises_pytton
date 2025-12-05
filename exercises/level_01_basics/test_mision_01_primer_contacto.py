from mision_01_primer_contacto import Comunicador

def test_comunicador():
    com = Comunicador()
    
    # Test estado inicial
    assert com.enviar_mensaje("Hola") == "Error: Sin señal", "No debería transmitir sin sintonizar"
    
    # Test sintonización
    com.sintonizar(104.5)
    respuesta = com.enviar_mensaje("Hola Mundo")
    assert respuesta == "[Canal 104.5]: Hola Mundo", "El formato del mensaje es incorrecto"
    
    # Test cambio de canal
    com.sintonizar(99.9)
    respuesta = com.enviar_mensaje("SOS")
    assert respuesta == "[Canal 99.9]: SOS", "Debe respetar el nuevo canal sintonizado"
