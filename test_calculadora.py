import pytest
from calculadora import calcular


def test_soma():
    assert calcular(3, 2, "+") == 5


def test_subtracao():
    assert calcular(10, 4, "-") == 6


def test_multiplicacao():
    assert calcular(3, 4, "*") == 12


def test_divisao():
    assert calcular(10, 2, "/") == 5.0


def test_divisao_por_zero():
    with pytest.raises(ValueError, match="Divisao por zero"):
        calcular(5, 0, "/")


def test_operacao_invalida():
    with pytest.raises(ValueError, match="Operacao desconhecida"):
        calcular(1, 2, "%")
