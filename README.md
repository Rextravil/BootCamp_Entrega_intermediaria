# 💸 Sistema de Gastos Pessoais

Aplicação web em **Flask** para controle de despesas pessoais com exibição de
indicadores econômicos em tempo real — SELIC, CDI e IPCA — consumidos da
[BrasilAPI](https://brasilapi.com.br).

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

## 🔗 Integração com API Pública

A aplicação consome o endpoint da **BrasilAPI**:

```
GET https://brasilapi.com.br/api/taxas/v1
```

**Exemplo de resposta:**

```json
[
  { "nome": "SELIC", "valor": 10.5 },
  { "nome": "CDI",   "valor": 10.4 },
  { "nome": "IPCA",  "valor": 4.83 }
]
```

A função `obter_indicadores()` em `services/indicadores_service.py`:
- Faz a requisição com `requests`
- Valida `status_code == 200`
- Filtra apenas SELIC, CDI e IPCA
- Retorna `None` em caso de erro

Esses indicadores são exibidos na interface como referência econômica
para o usuário contextualizar seus gastos pessoais.

---

## ✨ Funcionalidades

- **📊 Indicadores em tempo real** — SELIC, CDI e IPCA via BrasilAPI
- **➕ Adicionar gasto** — descrição, categoria, valor e data
- **📋 Listar gastos** — tabela ordenada por data (mais recente primeiro)
- **📉 Resumo por categoria** — barras proporcionais ao total gasto
- **🗑️ Remover gasto** — por ID com confirmação
- **💾 Persistência** — dados salvos em `gastos.json`

### Categorias disponíveis

Alimentação · Transporte · Saúde · Educação · Lazer · Moradia · Roupas · Outros

---

## ☁️ Deploy na Render

### Configuração

| Campo | Valor |
|---|---|
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `gunicorn app:app` |
| **Environment** | Python 3.11 |

### Passos

1. Acesse [render.com](https://render.com) e crie conta gratuita
2. Clique em **New → Web Service**
3. Conecte seu repositório GitHub
4. Preencha os campos acima
5. Clique em **Deploy**

🔗 **Link do deploy:** `https://gastos-pessoais.onrender.com` *(substituir pelo link real)*

---

## 🔄 Fluxo Git Completo

```bash
# Inicializar repositório
git init
git remote add origin https://github.com/<seu-usuario>/gastos-pessoais.git

# Criar branch de entrega
git checkout -b entrega-intermediaria

# Commitar por responsabilidade
git add app.py
git commit -m "feat: rotas Flask para listar, adicionar e remover gastos"

git add services/indicadores_service.py
git commit -m "feat: integração com BrasilAPI para obter SELIC, CDI e IPCA"

git add services/gastos_service.py
git commit -m "feat: serviço de CRUD e cálculos das despesas pessoais"

git add templates/index.html
git commit -m "feat: interface HTML com indicadores da API e formulário de gastos"

git add tests/test_api.py
git commit -m "test: testes de integração com BrasilAPI e testes unitários"

git add .github/workflows/ci.yml
git commit -m "ci: pipeline GitHub Actions com pytest e ruff"

git add requirements.txt README.md
git commit -m "docs: requirements e README com instruções de uso e deploy"

# Subir branch
git push origin entrega-intermediaria
```

---

## 📬 Exemplo de Pull Request

**Título:** `feat: entrega intermediária — Sistema de Gastos Pessoais`

```
## O que foi implementado
- Integração com API pública BrasilAPI (SELIC, CDI, IPCA em tempo real)
- CRUD completo de gastos pessoais (adicionar / listar / remover)
- Agrupamento por categoria com barras visuais proporcionais
- Validações de entrada com mensagens de erro
- Persistência em JSON local
- Testes de integração com API + testes unitários (pytest)
- Pipeline CI/CD com GitHub Actions

## Como testar
1. `pip install -r requirements.txt`
2. `python app.py` → http://localhost:5000
3. `pytest tests/test_api.py -v`

## Checklist
- [x] Código funcional e testado
- [x] Integração com API pública funcionando
- [x] Todos os testes passando
- [x] README atualizado
- [x] CI configurado e passando
```

---

## 🐛 Exemplo de Issue

**Título:** `[Feature] Mostrar variação do IPCA mês a mês`

```
## Descrição
Atualmente o sistema exibe apenas o IPCA atual.
Seria útil mostrar o histórico dos últimos meses para contextualizar
a inflação nos gastos registrados.

## Proposta
- Consumir endpoint: https://brasilapi.com.br/api/ipca/v1
- Exibir mini-gráfico de barras com os últimos 6 meses
- Comparar o total de gastos do usuário com a inflação do período

## Critérios de Aceite
- [ ] Endpoint de histórico integrado ao serviço
- [ ] Gráfico visível na interface
- [ ] Testes atualizados para o novo endpoint

## Prioridade
Média
```

---

## 📄 Licença

Projeto de uso acadêmico. Livre para estudo e adaptação.
