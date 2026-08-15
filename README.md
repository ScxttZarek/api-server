# API Server

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.111.0-green)](https://fastapi.tiangolo.com/)
[![Uvicorn](https://img.shields.io/badge/Uvicorn-0.30.1-yellow)](https://www.uvicorn.org/)

API REST completa para CRUD de itens usando FastAPI e Pydantic.

## 🚀 Funcionalidades

- CRUD completo (GET, POST, PUT, DELETE)
- Validação automática com Pydantic
- Documentação interativa em `/docs`
- Armazenamento em memória (fácil de trocar por banco real)

## 📦 Como rodar

```bash
pip install -r requirements.txt
uvicorn api_server:app --reload
```

Acesse `http://localhost:8000/docs` para a documentação Swagger.

## 🧪 Exemplo de requisição

**POST /items**
```json
{
  "name": "Notebook",
  "description": "Notebook Dell XPS",
  "price": 4500.00
}
```

**Resposta:**
```json
{
  "id": 1,
  "name": "Notebook",
  "description": "Notebook Dell XPS",
  "price": 4500.0
}
```

## 📄 Licença

MIT
