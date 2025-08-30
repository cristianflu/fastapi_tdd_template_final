# FastAPI TDD Template - Versão Final

Projeto template completo de uma API FastAPI com CRUD, testes TDD, conexão com MongoDB e exemplos de payloads.

## Como usar

### 1. Criar e ativar ambiente virtual
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux / Mac
source venv/bin/activate
```

### 2. Instalar dependências
```bash
pip install -r requirements.txt
```

### 3. Configurar MongoDB
- Certifique-se de ter o MongoDB rodando localmente em `mongodb://localhost:27017`
- O banco utilizado será `store` e a coleção `products`

### 4. Rodar a API
```bash
uvicorn app.main:app --reload
```
- Acesse a documentação: `http://127.0.0.1:8000/docs`

### 5. Rotas e exemplos de payloads

- **POST /products** - Criar produto
```json
{
  "name": "Camiseta",
  "price": 59.9
}
```

- **GET /products** - Listar produtos
- **PUT /products/{id}** - Atualizar produto
```json
{
  "price": 100.0
}
```

- **DELETE /products/{id}** - Deletar produto

### 6. Rodar testes
```bash
pytest
```
Todos os testes de CRUD e schemas estão incluídos e devem passar.