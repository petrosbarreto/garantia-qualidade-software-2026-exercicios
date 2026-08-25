from multa import calcular_multa

def test_calcular_multa():
    assert calcular_multa(0, 1.0) == 0.0
    
    assert calcular_multa(-3, 1.0) == 0.0
    
    assert calcular_multa(5, 2.0) == 10.0

    assert calcular_multa(3, 2.5) == 7.5