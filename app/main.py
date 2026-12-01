"""Ponto de entrada da aplicação FastAPI."""

from fastapi import FastAPI

from app.routes import router as livros_router

app = FastAPI(
    title="API do Acervo da Biblioteca",
    description="Consulta de livros do acervo da biblioteca.",
    version="1.0.0",
)

app.include_router(livros_router)
