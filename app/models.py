"""Modelos (schemas) de dados da API."""

from pydantic import BaseModel, Field, field_validator


class Livro(BaseModel):
    """Representa um livro do acervo."""

    id: int = Field(gt=0, description="Identificador do livro (maior que zero).")
    titulo: str = Field(description="Título do livro (não pode ser vazio).")
    autor: str = Field(description="Autor do livro (não pode ser vazio).")
    ano_publicacao: int = Field(gt=0, description="Ano de publicação (maior que zero).")
    disponivel: bool = Field(description="Indica se está disponível para empréstimo.")

    @field_validator("titulo", "autor")
    @classmethod
    def nao_pode_ser_vazio(cls, valor: str) -> str:
        # strip() garante que um texto só com espaços também seja rejeitado.
        valor_limpo = valor.strip()
        if not valor_limpo:
            raise ValueError("O campo não pode ser vazio.")
        return valor_limpo
