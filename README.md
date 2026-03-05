# 📚 API de Sistema Bancário em Python

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![SQLAlchemy](https://img.shields.io/badge/sqlalchemy-%23D71F00.svg?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![SQLite](https://img.shields.io/badge/sqlite-%2307405e.svg?style=for-the-badge&logo=sqlite&logoColor=white)
![Pydantic](https://img.shields.io/badge/pydantic-%23E92063.svg?style=for-the-badge&logo=pydantic&logoColor=white)
![JWT](https://img.shields.io/badge/JWT-black?style=for-the-badge&logo=JSON%20web%20tokens)

Repositório de uma API em Python que controla o cadastro de clientes, contas e transações de um sistema bancário.

## 🚀 Tecnologias

- Python 3.x
- FastAPI
- SQLAlchemy (async)
- Pydantic v2
- Alembic
- JWT (PyJWT)
- SQLite

## ⚙️ Funcionalidades

- Autenticação via JWT
- Cadastro e gestão de clientes (PF e PJ)
- Cadastro e gestão de contas (corrente e poupança)
- Controle de transações (depósitos, saques, transferências e pagamentos)

## 🛠️ Instalação e Execução

### Pré-requisitos

- Python 3.11+
- pip

### Passos

1. Clone o repositório
```bash
git clone https://github.com/rafaelbaratta/API-Sistema-Bancario-Python.git
cd API-Sistema-Bancario-Python
```

2. Crie e ative o virtualenv
```bash
python -m venv .venv
.venv\Scripts\activate # Windows
source .venv/bin/activate # Linux/MacOs
```

3. Instale as dependências
```bash
pip install -r requirements.txt
```

4. Configure o .env
```
DATABASE_URL= # Endereço do banco de dados
JWT_SECRET= # String secreta para criptografar o token
JWT_ALGORITHM= # Algoritmo de criptografia
JWT_ISSUER= # Identificador do emissor do token
JWT_AUDIENCE= # Identificador do destinatário do token
```

5. Execute as migrações
```
alembic revision --autogenerate -m "cria as tabelas do banco"
alembic upgrade head
```

6. Inicie o servidor
```
uvicorn src.main:app --reload
```

## 📁 Estrutura do Projeto
```
src/
├── controllers/             # Camada que recebe as requisições HTTP e retornam a resposta da API
├── models/                  # Representam a estrutura dos dados armazenados no banco
├── repositories/            # Camada responsável pela persistência dos dados
├── schemas/                 # Definem e validam as estruturas dos dados de entrada
├── services/                # Camada de contém a lógica de negócio e processam os dados da API
├── utils/                   # Arquivos complementares do projeto
├── views/                   # Visualização dos dados exibidos pela API
├── config.py                # Arquivo de configuração das variáveis de ambiente do .env
├── database.py              # Arquivo de conexão com o banco de dados
├── exception_handlers.py    # Arquivo de tratamento das exceções da API
├── exceptions.py            # Arquivo de declaração das exceções que podem ocorrer
├── main.py                  # Arquivo principal do projeto que concentra os routers e exception_handlers
└── security.py              # Arquivo responsável por implementar a autenticação
```

Fluxo das camadas: Usuário -> `controller` (recebe a requisição) -> `service` (processa os dados) -> `repository` (salva os dados) -> `database`

## Endpoints da API

A documentação completa e interativa dos endpoints está disponível via Swagger UI após iniciar o servidor:

- **Swagger UI**: http://localhost:8000/docs
- **Redoc**: http://localhost:8000/redoc

### Visão geral das rotas

| Prefixo | Descrição | Métodos |
|---|---|---|
| `/auth` | Autenticação | (Post) |
| `/customer` | Listagem geral de clientes | (Get) |
| `/customer/natural-person` | Gestão de clientes Pessoa Física | (Post, Get, Patch, Delete) |
| `/customer/legal-entity` | Gestão de clientes Pessoa Jurídica | (Post, Get, Patch, Delete) |
| `/account` | Listagem geral de contas | (Get) |
| `/account/current-account` | Gestão de contas correntes | (Post, Get, Patch, Delete) |
| `/account/savings-account` | Gestão de contas poupança | (Post, Get, Patch, Delete) |
| `/transaction` | Transações e transferências | (Post, Get) |

* Obs.: Autenticação feita de forma básica, apenas para efeitos de aprendizado e aplicação prática simples.

# 👤 Autor

### Rafael Vinicius Baratta

🔗 [GitHub](https://github.com/rafaelbaratta)

💼 [LinkedIn](https://www.linkedin.com/in/rafaelbaratta/)

📧 [rafaelbaratta@hotmail.com](mailto:rafaelbaratta@hotmail.com)
