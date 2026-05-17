"""
Testes para o módulo calculadora
"""
import sys
import os

# Adiciona o diretório src ao path para importar calculadora
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from calculadora import somar, subtrair, multiplicar, dividir


def test_somar_dois_numeros_positivos():
    """Testa a soma de dois números positivos"""
    # ARRANGE (Preparar)
    a = 3
    b = 5
    
    # ACT (Agir)
    resultado = somar(a, b)
    
    # ASSERT (Verificar)
    assert resultado == 8


def test_somar_numero_positivo_e_negativo():
    """Testa a soma de um número positivo com um negativo"""
    # ARRANGE
    a = 10
    b = -3
    
    # ACT
    resultado = somar(a, b)
    
    # ASSERT
    assert resultado == 7


def test_somar_dois_numeros_negativos():
    """Testa a soma de dois números negativos"""
    # ARRANGE
    a = -5
    b = -3
    
    # ACT
    resultado = somar(a, b)
    
    # ASSERT
    assert resultado == -8


def test_somar_com_zero():
    """Testa a soma com zero"""
    # ARRANGE
    a = 7
    b = 0
    
    # ACT
    resultado = somar(a, b)
    
    # ASSERT
    assert resultado == 7