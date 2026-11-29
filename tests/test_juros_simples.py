
import pytest
from fincalc import calcular_juros_simples


def test_juros_simples_padrao():
    # Arrange & Act
    resultado = calcular_juros_simples(1000.0, 5.0, 2)

    # Assert
    assert resultado == pytest.approx(1100.0)


def test_juros_simples_taxa_zero():
    # Arrange & Act
    resultado = calcular_juros_simples(1000.0, 0.0, 2)

    # Assert
    assert resultado == pytest.approx(1000.0)


def test_juros_simples_tempo_zero():
    # Arrange & Act
    resultado = calcular_juros_simples(1000.0, 5.0, 0)

    # Assert
    assert resultado == pytest.approx(1000.0)
