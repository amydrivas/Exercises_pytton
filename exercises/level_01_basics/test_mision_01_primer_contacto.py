from mision_01_primer_contacto import hello_world

def test_hello_world():
    assert hello_world() == "Hola Mundo", "El comunicador falló. Debe retornar 'Hola Mundo' exacto."
