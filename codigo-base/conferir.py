"""Exemplos para conferência manual. Não calcula nota nem inicia o Flask."""

from copy import deepcopy

from dados import oficinas
from processamento import filtrar_oficinas, validar_grupo


def mostrar(caso, funcao, argumentos, esperado):
    print(f"\n{caso}")
    print("  Esperado:", esperado)
    try:
        print("  Obtido:  ", repr(funcao(*argumentos)))
    except Exception as falha:
        print("  Falha:   ", type(falha).__name__, falha)


if __name__ == "__main__":
    print("Compare os resultados. As mensagens podem ter outras palavras.")
    for entrada, esperado in [
        (" 4 ", (4, None)),
        ("   ", "(None, aviso de campo obrigatório)"),
        ("dois", "(None, aviso de número inteiro)"),
        ("3.0", "(None, aviso de número inteiro)"),
        ("0", "(None, aviso do intervalo de 1 a 8)"),
        ("1", (1, None)),
        ("8", (8, None)),
        ("9", "(None, aviso do intervalo de 1 a 8)"),
    ]:
        mostrar(f"Validar {entrada!r}", validar_grupo, (entrada,), esperado)

    print("\nConfira se os registros estão completos e na ordem indicada.")
    for tamanho, esperado in [
        (2, "lista com os registros de Robótica, Cordel e Fotografia"),
        (4, "lista com os registros de Robótica e Fotografia"),
        (6, "lista com o registro de Fotografia"),
        (8, []),
    ]:
        mostrar(f"Grupo de {tamanho}", filtrar_oficinas, (deepcopy(oficinas), tamanho), esperado)
    mostrar("Lista vazia", filtrar_oficinas, ([], 1), [])
