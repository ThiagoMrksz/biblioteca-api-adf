"""Exceções de domínio da aplicação.

Ficam separadas da camada HTTP: o repositório só sabe dizer que o livro
não existe; quem decide que isso vira um HTTP 404 é a camada da API.
"""


class LivroNaoEncontradoError(Exception):
    """Lançada quando não existe livro com o identificador informado."""

    def __init__(self, livro_id: int) -> None:
        self.livro_id = livro_id
        super().__init__(f"Livro com id {livro_id} não encontrado.")
