# IA OpenFinance

MVP de controle de gastos com Open Finance e IA — conecta contas bancárias, categoriza transações e gera insights financeiros.

## Stack

- **Backend:** Python 3 · FastAPI · Uvicorn
- **Frontend:** HTML/CSS/JS (Jinja2 templates)
- **Banco de dados planejado:** MySQL · Redis
- **Open Finance:** Pluggy
- **IA:** LLM + Embeddings

## Estrutura

```
iaopenfinance/
├── main.py                 # app FastAPI centralizado aqui
├── requirements.txt
└── app/
    ├── routes/
    │   └── auth.py         # rotas GET / e POST /api/login
    ├── templates/
    │   └── login.html
    └── static/
        ├── css/style.css
        └── js/login.js
```

## Como rodar

### Pré-requisitos

- Python 3.10+

### Instalação

```bash
pip install -r requirements.txt
```

### Iniciar o servidor

```bash
uvicorn main:app --reload
```

O servidor sobe em `http://localhost:8000`.

## Rotas disponíveis

| Método | Rota        | Descrição                        |
|--------|-------------|----------------------------------|
| GET    | `/`         | Tela de login                    |
| POST   | `/api/login`| Autenticação (JSON)              |
| GET    | `/docs`     | Swagger UI (documentação da API) |
| GET    | `/redoc`    | ReDoc (documentação alternativa) |

## Credenciais de teste

| Usuário | Senha    |
|---------|----------|
| admin   | secret   |

## Documentação da API

Com o servidor rodando, acesse:

| Interface   | URL                                          |
|-------------|----------------------------------------------|
| Swagger UI  | http://localhost:8000/docs                   |
| ReDoc       | http://localhost:8000/redoc                  |

## Roadmap (MVP)

- [x] Autenticação (login)
- [ ] Integração Open Finance (Pluggy)
- [ ] IA de categorização de gastos
- [ ] Dashboard financeiro
- [ ] IA de insights
- [ ] Chat financeiro

Veja o documento completo do produto em [MVP_IA_OpenFinance.md](MVP_IA_OpenFinance.md).
# iaopenfinance
# iaopenfinance
