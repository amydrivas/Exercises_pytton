from mision_03_detector_de_energia import es_positivo

def test_es_positivo():
    assert es_positivo(10) is True, "Fallo: 10 unidades de energía deberían ser positivas."
    assert es_positivo(1) is True, "Fallo: 1 unidad de energía debería ser positiva."
    assert es_positivo(0) is False, "Fallo: 0 de energía no es suficiente (debe ser > 0)."
    assert es_positivo(-5) is False, "Fallo: Energía negativa detectada. Peligro."
