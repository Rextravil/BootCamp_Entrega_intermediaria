"""
Testes do Sistema de Gastos Pessoais.

Inclui:
- Teste de integração com a API pública (BrasilAPI)
- Testes unitários do serviço de gastos

Execute com: pytest tests/test_api.py -v
"""

import sys
import os
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from indicadores_service import obter_indicadores
from gastos_service import (
    adicionar_gasto,
    remover_gasto,
    carregar_gastos,
    salvar_gastos,
    calcular_total,
    calcular_por_categoria,
)


# ─────────────────────────────────────────────────────────────
#  FIXTURE
# ─────────────────────────────────────────────────────────────

@pytest.fixture(autouse=True)
def diretorio_temporario(tmp_path, monkeypatch):
    """Isola cada teste em seu próprio diretório temporário."""
    monkeypatch.chdir(tmp_path)


# ─────────────────────────────────────────────────────────────
#  INTEGRAÇÃO COM API PÚBLICA — BrasilAPI
# ─────────────────────────────────────────────────────────────

def test_obter_indicadores_nao_retorna_none():
    """A função deve retornar dados ao consultar a BrasilAPI."""
    resultado = obter_indicadores()
    assert resultado is not None, (
        "obter_indicadores() retornou None. "
        "Verifique a conexão com https://brasilapi.com.br/api/taxas/v1"
    )


def test_indicadores_e_lista():
    """O retorno deve ser uma lista."""
    resultado = obter_indicadores()
    if resultado is not None:
        assert isinstance(resultado, list)


def test_indicadores_contem_nome_e_valor():
    """Cada indicador deve ter os campos 'nome' e 'valor'."""
    resultado = obter_indicadores()
    if resultado:
        for item in resultado:
            assert "nome" in item, f"Campo 'nome' ausente em: {item}"
            assert "valor" in item, f"Campo 'valor' ausente em: {item}"


def test_indicadores_valor_e_numero():
    """O campo 'valor' de cada indicador deve ser numérico."""
    resultado = obter_indicadores()
    if resultado:
        for item in resultado:
            assert isinstance(item["valor"], (int, float)), (
                f"Valor não numérico: {item}"
            )


def test_indicadores_valor_positivo():
    """Todos os valores de taxa devem ser positivos."""
    resultado = obter_indicadores()
    if resultado:
        for item in resultado:
            assert item["valor"] > 0, f"Taxa negativa inesperada: {item}"


def test_indicadores_nomes_conhecidos():
    """Os indicadores retornados devem estar entre SELIC, CDI e IPCA."""
    resultado = obter_indicadores()
    if resultado:
        nomes = {item["nome"] for item in resultado}
        assert nomes.issubset({"SELIC", "CDI", "IPCA"}), (
            f"Nomes inesperados retornados: {nomes}"
        )


# ─────────────────────────────────────────────────────────────
#  CRUD DE GASTOS
# ─────────────────────────────────────────────────────────────

def test_adicionar_cria_registro():
    gasto = adicionar_gasto("Mercado", "Alimentação", 150.0, "2024-07-01")
    assert gasto["descricao"] == "Mercado"
    assert gasto["valor"] == 150.0
    assert gasto["id"] == 1


def test_ids_incrementais():
    g1 = adicionar_gasto("Uber", "Transporte", 25.0, "2024-07-01")
    g2 = adicionar_gasto("Farmácia", "Saúde", 40.0, "2024-07-02")
    assert g2["id"] == g1["id"] + 1


def test_remover_existente():
    adicionar_gasto("Netflix", "Lazer", 45.0, "2024-07-01")
    assert remover_gasto(1) is True
    assert carregar_gastos() == []


def test_remover_inexistente():
    assert remover_gasto(999) is False


def test_calcular_total():
    gastos = [{"valor": 100.0}, {"valor": 50.5}, {"valor": 9.5}]
    assert calcular_total(gastos) == 160.0


def test_calcular_total_vazio():
    assert calcular_total([]) == 0.0


def test_calcular_por_categoria():
    gastos = [
        {"categoria": "Alimentação", "valor": 100.0},
        {"categoria": "Alimentação", "valor": 50.0},
        {"categoria": "Transporte",  "valor": 30.0},
    ]
    resultado = calcular_por_categoria(gastos)
    assert resultado["Alimentação"] == 150.0
    assert resultado["Transporte"] == 30.0


def test_persistencia():
    dados = [{"id": 1, "descricao": "Teste", "categoria": "Outros",
              "valor": 10.0, "data": "2024-07-01"}]
    salvar_gastos(dados)
    assert carregar_gastos() == dados


def test_carregar_sem_arquivo():
    assert carregar_gastos() == []
