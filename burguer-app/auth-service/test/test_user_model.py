import pytest
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models.user_model import serialize_user

def test_serialize_user_completo():
    # Entrada de teste para a função serialize_user com todos os campos preenchidos.
    user = { 
        "email": "test@example.com",
        "name": "Test User",
        "address": "123 Test St",
        "role": "admin"
    }
    resultado = serialize_user(user) # Passando o dicionário de usuário completo para a função serialize_user de produção.
    esperado = {
        "email": "test@example.com",
        "name": "Test User",
        "address": "123 Test St",
        "role": "admin"
    }
    assert resultado == esperado # Verifica se o resultado(entrada) da serialização corresponde ao esperado(saída).


def test_serialize_user_incompleto():

    user = {
        "email": "test@example.com",
    }
    resultado = serialize_user(user)

    esperado = {
        "email": "test@example.com",
        "name": "",
        "address": "",
        "role": "cliente"
    }
    assert resultado == esperado

def test_serialize_user_vazio():
    user = {}
    resultado = serialize_user(user)

    esperado = {
        "email": None,
        "name": "",
        "address": "",
        "role": "cliente"
    }
    assert resultado == esperado

def test_serialize_user_inteiro():
    with pytest.raises(AttributeError):
        serialize_user(123456)  # Passando um inteiro em vez de um dicionário para a função serialize_user.

def test_serialize_user_string():
    with pytest.raises(AttributeError):
        serialize_user("string de teste")  # Passando uma string em vez de um dicionário para a função serialize_user.

def test_serialize_user_lista():
    with pytest.raises(AttributeError):
        serialize_user([])  # Passando uma lista em vez de um dicionário para a função serialize_user.

def test_serialize_user_none():
    with pytest.raises(AttributeError):
        serialize_user(None)  # Passando None em vez de um dicionário para a função serialize_user.

def test_serialize_user_valores_inesperados():
    user = {
        "email": 123456,  # Valor inesperado: inteiro em vez de string
        "name": ["Nome inesperado", "Outro nome"],
        "address": {"rua": "Rua Teste, 123"},
        "role": True,
    }
    resultado = serialize_user(user)

    esperado = {
        "email": 123456,
        "name": ["Nome inesperado", "Outro nome"],
        "address": {"rua": "Rua Teste, 123"},
        "role": True
    }
    assert resultado == esperado


def test_serialize_user_dict_none():
    user = {
        "email": None,
        "name": None,
        "address": None,
        "role": None
    }
    resultado = serialize_user(user)

    esperado = {
        "email": None,
        "name": None,
        "address": None,
        "role": None
    }
    assert resultado == esperado