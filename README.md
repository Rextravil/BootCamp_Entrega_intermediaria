# 💸 Sistema de Gastos Pessoais

Aplicação web em **Flask** para controle de despesas pessoais com exibição de
indicadores econômicos em tempo real — SELIC, CDI e IPCA — consumidos da
BrasilAPI.

---

## 🖥️ Tecnologias Utilizadas

| Tecnologia | Versão | Função |
|---|---|---|
| Python | 3.11 | Linguagem principal |
| Flask | 3.0.3 | Framework web |
| Requests | 2.32.3 | Requisições HTTP à API pública |
| Pytest | 8.2.2 | Testes de integração e unitários |
| Gunicorn | 22.0.0 | Servidor WSGI para produção |

---

## 📁 Estrutura do Projeto

```
gastos-pessoais/
│
├── app.py                          # Aplicação Flask (rotas e controllers)
├── requirements.txt                # Dependências do projeto
├── gastos.json                     # Banco local (gerado automaticamente)
├── README.md                       # Este arquivo
│
├── services/
│   ├── __init__.py
│   ├── indicadores_service.py      # Integração com BrasilAPI (SELIC/CDI/IPCA)
│   └── gastos_service.py           # CRUD e cálculos das despesas
│
├── templates/
│   └── index.html                  # Interface HTML completa
│
├── tests/
│   ├── __init__.py
│   └── test_api.py                 # Testes de integração (API) + unitários
│
└── .github/
    └── workflows/
        └── ci.yml                  # Pipeline GitHub Actions
```

---

## ▶️ Como Executar Localmente

### 1. Clone o repositório

```bash
git clone https://github.com/<seu-usuario>/gastos-pessoais.git
cd gastos-pessoais
```

### 2. Crie e ative o ambiente virtual

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux / macOS
python3 -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Inicie a aplicação

```bash
python app.py
```

Acesse: [http://localhost:5000](http://localhost:5000)

---

## 🧪 Como Rodar os Testes

```bash
pytest tests/test_api.py -v
```

### O que é testado:

| Categoria | Teste |
|---|---|
| **Integração com API** | Retorno não nulo da BrasilAPI |
| **Integração com API** | Retorno é uma lista |
| **Integração com API** | Campos `nome` e `valor` presentes |
| **Integração com API** | Valores são numéricos e positivos |
| **Integração com API** | Nomes são SELIC, CDI ou IPCA |
| **CRUD** | Adicionar, remover, IDs incrementais |
| **Cálculos** | Total, agrupamento por categoria |
| **Persistência** | Salvar e carregar JSON |

> ⚠️ Os testes de integração com a API exigem conexão com a internet.

---
