"""
Serviço de Gastos Pessoais.
Responsável pela persistência e cálculos das despesas do usuário.
"""

import json
import os
from datetime import date
from collections import defaultdict

ARQUIVO = "gastos.json"


def carregar_gastos() -> list[dict]:
    """Lê e retorna todos os gastos do arquivo JSON."""
    if not os.path.exists(ARQUIVO):
        return []
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        return json.load(f)


def salvar_gastos(gastos: list[dict]) -> None:
    """Persiste a lista de gastos no arquivo JSON."""
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(gastos, f, ensure_ascii=False, indent=2)


def adicionar_gasto(descricao: str, categoria: str, valor: float, data: str) -> dict:
    """Cria um novo gasto, persiste e retorna o objeto criado."""
    gastos = carregar_gastos()
    novo_id = max((g["id"] for g in gastos), default=0) + 1

    novo = {
        "id": novo_id,
        "descricao": descricao.strip(),
        "categoria": categoria or "Outros",
        "valor": round(float(valor), 2),
        "data": data or str(date.today()),
    }

    gastos.append(novo)
    salvar_gastos(gastos)
    return novo


def remover_gasto(gasto_id: int) -> bool:
    """Remove o gasto com o ID informado. Retorna True se removido."""
    gastos = carregar_gastos()
    novos = [g for g in gastos if g["id"] != gasto_id]
    if len(novos) == len(gastos):
        return False
    salvar_gastos(novos)
    return True


def calcular_total(gastos: list[dict]) -> float:
    """Retorna o valor total de todos os gastos."""
    return round(sum(g["valor"] for g in gastos), 2)


def calcular_por_categoria(gastos: list[dict]) -> dict[str, float]:
    """Agrupa e soma os gastos por categoria, ordenado do maior para o menor."""
    totais: dict[str, float] = defaultdict(float)
    for g in gastos:
        totais[g["categoria"]] += g["valor"]
    return dict(sorted(totais.items(), key=lambda x: x[1], reverse=True))
