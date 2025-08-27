# 🏪 Store API - FastAPI

Este projeto foi desenvolvido como parte de um desafio de **Python com FastAPI** do curso da [DIO](https://www.dio.me/).  
Trata-se de uma API simples para gerenciar **produtos**, implementando operações CRUD (Create, Read, Update, Delete).

---

## 🚀 Tecnologias utilizadas
- [Python 3.10+](https://www.python.org/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [Uvicorn](https://www.uvicorn.org/)

---

## ⚙️ Como executar o projeto localmente

1. Clone este repositório:
   ```bash
   git clone https://github.com/euviniaraujo/store_api.git

Entre no diretório:

bash

Copiar código

cd store_api

Crie um ambiente virtual e ative:

bash

Copiar código

python -m venv .venv

.venv\Scripts\activate   # Windows
source .venv/bin/activate  # Linux/Mac
Instale as dependências:

bash

Copiar código

pip install -r requirements.txt

Execute a aplicação:

bash

Copiar código

uvicorn app.main:app --reload

🌐 Endpoints disponíveis

GET / → Rota inicial (mensagem de boas-vindas)

POST /produtos → Criar um produto

GET /produtos → Listar todos os produtos

GET /produtos/{id} → Buscar produto por ID

PUT /produtos/{id} → Atualizar produto por ID

DELETE /produtos/{id} → Deletar produto por ID

📖 Documentação interativa
Após rodar a aplicação, acesse no navegador:

Swagger: http://127.0.0.1:8000/docs

ReDoc: http://127.0.0.1:8000/redoc

✨ Melhorias futuras

Integração com banco de dados (PostgreSQL ou MongoDB)

Criação de testes unitários com Pytest

Autenticação e autorização de usuários

👨‍💻 Autor: Vinícius Araújo

Projeto desenvolvido como parte de aprendizado na DIO.