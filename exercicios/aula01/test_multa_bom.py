from multa import calcular_multa


def test_calcular_multa():
    assert calcular_multa(0, 1.0) == 0.0
    assert calcular_multa(5, 1.0) == 5.0
    assert calcular_multa(-2, 1.0) == 0.0
    assert calcular_multa(6, 0.5) == 3.0