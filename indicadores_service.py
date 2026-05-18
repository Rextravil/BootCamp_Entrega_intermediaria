"""
Serviço de Indicadores Econômicos.
Consome a API pública BrasilAPI para obter taxas como SELIC, CDI e IPCA,
indicadores diretamente relacionados às finanças pessoais.

Documentação da API: https://brasilapi.com.br/docs#tag/Taxas-de-Juros
Endpoint: GET https://brasilapi.com.br/api/taxas/v1
"""

import requests

API_URL = "https://brasilapi.com.br/api/taxas/v1"

# Taxas de interesse para finanças pessoais
TAXAS_INTERESSE = {"SELIC", "CDI", "IPCA"}


def obter_indicadores() -> list[dict] | None:
    """
    Faz requisição GET à BrasilAPI e retorna os indicadores econômicos.

    Filtra apenas as taxas relevantes para finanças pessoais:
    SELIC (taxa básica de juros), CDI (rendimento), IPCA (inflação).

    Returns:
        list[dict]: Lista de indicadores com nome e valor,
                    ex: [{"nome": "SELIC", "valor": 10.5}, ...]
        None: em caso de erro de conexão ou resposta inválida.
    """
    try:
        response = requests.get(API_URL, timeout=5)

        if response.status_code != 200:
            print(f"[ERRO] Status inesperado da API: {response.status_code}")
            return None

        dados = response.json()

        # Filtra e formata apenas as taxas de interesse
        indicadores = [
            {"nome": item["nome"], "valor": item["valor"]}
            for item in dados
            if item.get("nome") in TAXAS_INTERESSE
        ]

        return indicadores if indicadores else None

    except requests.exceptions.RequestException as e:
        print(f"[ERRO] Falha na requisição: {e}")
        return None
    except (KeyError, ValueError) as e:
        print(f"[ERRO] Falha ao processar resposta da API: {e}")
        return None
