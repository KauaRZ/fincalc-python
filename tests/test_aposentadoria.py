
import pytest
from fincalc import calcular_aposentadoria


def test_aposentadoria_padrao():
    # Arrange & Act
    resultado = calcular_aposentadoria(10000.0, 500.0, 10, 6.0)

    # Assert
    assert resultado == pytest.approx(100543.34, abs=0.01)


def test_aposentadoria_tempo_zero():
    # Arrange & Act
    resultado = calcular_aposentadoria(10000.0, 500.0, 0, 6.0)

    # Assert
    assert resultado == pytest.approx(10000.0)


def test_aposentadoria_sem_rendimento():
    # Arrange & Act
    resultado = calcular_aposentadoria(1000.0, 100.0, 1, 0.0)

    # Assert
    assert resultado == pytest.approx(2200.0)
