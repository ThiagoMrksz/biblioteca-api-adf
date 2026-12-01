# API do Acervo da Biblioteca

API em Python/FastAPI para consultar os livros de uma biblioteca. Os dados ficam em memória.

## Estrutura

```
app/
├── main.py         # cria a aplicação FastAPI e registra as rotas
├── routes.py       # camada da API: rotas, validação do id, conversão de erro em HTTP 404
├── repository.py   # acesso à coleção de livros (único lugar que lê o acervo)
├── models.py       # modelo Livro com validações (Pydantic)
└── exceptions.py   # exceção LivroNaoEncontradoError
tests/
└── test_livros.py  # testes automatizados
```

## Como executar

Requer Python 3.10 ou superior.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

A API ficará em http://127.0.0.1:8000 e a documentação interativa em http://127.0.0.1:8000/docs.

## Endpoints

| Método | Rota | Descrição | Respostas |
|--------|------|-----------|-----------|
| GET | `/livros` | Lista todos os livros | 200 (lista JSON; `[]` se vazio) |
| GET | `/livros/{livro_id}` | Busca livro por id | 200, 404 (não encontrado), 422 (id inválido: 0, negativo ou texto) |

### Exemplos

```bash
curl http://127.0.0.1:8000/livros
curl http://127.0.0.1:8000/livros/1      # 200
curl http://127.0.0.1:8000/livros/999    # 404
curl http://127.0.0.1:8000/livros/0      # 422
curl http://127.0.0.1:8000/livros/abc    # 422
```

## Testes

```bash
pytest
```

## Decisões de projeto

- **Separação de responsabilidades:** o repositório não conhece HTTP; apenas lança `LivroNaoEncontradoError`. A conversão para 404 é feita em `routes.py`.
- **Validação:** `Livro` exige `id` e `ano_publicacao` > 0 e `titulo`/`autor` não vazios; o `livro_id` da URL usa `Path(gt=0)`, gerando 422 automaticamente.
- **Injeção de dependência:** o repositório é entregue às rotas via `Depends`, o que permite testar com acervo vazio.
