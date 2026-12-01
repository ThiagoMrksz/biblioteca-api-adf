"""Rotas HTTP de livros (camada da API)."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, status

from app.exceptions import LivroNaoEncontradoError
from app.models import Livro
from app.repository import LivroRepository

router = APIRouter(prefix="/livros", tags=["Livros"])

# Instância única do repositório, compartilhada entre as requisições
# para que o acervo em memória seja o mesmo em todas as consultas.
_repositorio = LivroRepository()


def obter_repositorio() -> LivroRepository:
    """Dependência que entrega o repositório às rotas.

    Usar Depends permite trocar o repositório nos testes
    (app.dependency_overrides) sem alterar o código das rotas.
    """
    return _repositorio


RepositorioDep = Annotated[LivroRepository, Depends(obter_repositorio)]


@router.get("", response_model=list[Livro], summary="Lista todos os livros")
def listar_livros(repositorio: RepositorioDep) -> list[Livro]:
    """Retorna o acervo completo (lista vazia caso não haja livros)."""
    return repositorio.listar()


@router.get(
    "/{livro_id}",
    response_model=Livro,
    summary="Busca um livro pelo identificador",
    responses={status.HTTP_404_NOT_FOUND: {"description": "Livro não encontrado."}},
)
def buscar_livro(
    # gt=0 faz o FastAPI responder 422 para zero, negativos e texto
    # antes mesmo de a função ser executada.
    livro_id: Annotated[int, Path(gt=0, description="Identificador do livro.")],
    repositorio: RepositorioDep,
) -> Livro:
    try:
        return repositorio.buscar_por_id(livro_id)
    except LivroNaoEncontradoError as erro:
        # A exceção de domínio é traduzida para HTTP 404 somente aqui,
        # mantendo o repositório independente de detalhes de HTTP.
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(erro)) from erro
