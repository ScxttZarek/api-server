<div align="center">

<img src="https://img.shields.io/badge/Backend%20%C2%B7%20REST-F97316?style=for-the-badge" alt="Backend · REST">

# API Server

**API REST de itens com validação e documentação interativa.**

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](https://python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.111.0-green)](https://fastapi.tiangolo.com/)
[![Uvicorn](https://img.shields.io/badge/Uvicorn-0.30.1-yellow)](https://www.uvicorn.org/)

[Portfólio de ScxttZarek](https://github.com/ScxttZarek) · [Código-fonte](https://github.com/ScxttZarek/api-server)

</div>

---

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

## ⚠️ Ambiente de demonstração

- Use Python 3.9 ou superior: o código usa a anotação `dict[int, Item]`.
- A API não possui autenticação e seus dados ficam apenas na memória do processo; reiniciar o servidor perde os itens.
- O comando com `--reload` é para desenvolvimento local. Não exponha esta API à internet nem a utilize com dados sensíveis sem implementar autenticação, autorização e persistência.

## 📄 Licença

MIT

---

<div align="center">Projeto de <a href="https://github.com/ScxttZarek">ScxttZarek</a></div>
