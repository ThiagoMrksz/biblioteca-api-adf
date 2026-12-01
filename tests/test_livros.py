from fastapi.testclient import TestClient

from app.main import app
from app.repository import LivroRepository
from app.routes import obter_repositorio

client = TestClient(app)


def test_listar_livros_retorna_200_e_pelo_menos_cinco() -> None:
    resposta = client.get("/livros")
    assert resposta.status_code == 200
    assert len(resposta.json()) >= 5


def test_listar_livros_acervo_vazio_retorna_lista_vazia() -> None:
    app.dependency_overrides[obter_repositorio] = lambda: LivroRepository([])
    try:
        resposta = client.get("/livros")
    finally:
        app.dependency_overrides.clear()
    assert resposta.status_code == 200
    assert resposta.json() == []


def test_buscar_livro_existente_retorna_200() -> None:
    resposta = client.get("/livros/1")
    assert resposta.status_code == 200
    assert resposta.json()["id"] == 1


def test_buscar_livro_inexistente_retorna_404() -> None:
    assert client.get("/livros/999").status_code == 404


def test_id_invalido_retorna_422() -> None:
    for valor in ("0", "-1", "abc"):
        assert client.get(f"/livros/{valor}").status_code == 422
