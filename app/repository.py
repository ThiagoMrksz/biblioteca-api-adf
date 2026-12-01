"""Repositório de livros.

Toda a leitura da coleção em memória fica concentrada aqui. Se no futuro
o acervo passar a vir de um banco de dados, só este arquivo precisa mudar.
"""

from app.exceptions import LivroNaoEncontradoError
from app.models import Livro

# Acervo em memória (mínimo de cinco livros exigido pela atividade).
ACERVO_INICIAL: list[Livro] = [
    Livro(id=1, titulo="Dom Casmurro", autor="Machado de Assis", ano_publicacao=1899, disponivel=True),
    Livro(id=2, titulo="Grande Sertão: Veredas", autor="João Guimarães Rosa", ano_publicacao=1956, disponivel=False),
    Livro(id=3, titulo="Vidas Secas", autor="Graciliano Ramos", ano_publicacao=1938, disponivel=True),
    Livro(id=4, titulo="A Hora da Estrela", autor="Clarice Lispector", ano_publicacao=1977, disponivel=True),
    Livro(id=5, titulo="O Cortiço", autor="Aluísio Azevedo", ano_publicacao=1890, disponivel=False),
    Livro(id=6, titulo="Capitães da Areia", autor="Jorge Amado", ano_publicacao=1937, disponivel=True),
]


class LivroRepository:
    """Acesso aos livros armazenados em memória."""

    def __init__(self, livros: list[Livro] | None = None) -> None:
        # Recebe a coleção por parâmetro para facilitar testes (ex.: acervo vazio).
        # `is None` (e não `or`) para que uma lista vazia seja respeitada.
        self._livros: list[Livro] = list(ACERVO_INICIAL) if livros is None else list(livros)

    def listar(self) -> list[Livro]:
        """Retorna todos os livros (lista vazia se o acervo estiver vazio)."""
        return list(self._livros)

    def buscar_por_id(self, livro_id: int) -> Livro:
        """Retorna o livro com o id informado.

        Raises:
            LivroNaoEncontradoError: se nenhum livro tiver esse id.
        """
        for livro in self._livros:
            if livro.id == livro_id:
                return livro
        raise LivroNaoEncontradoError(livro_id)
