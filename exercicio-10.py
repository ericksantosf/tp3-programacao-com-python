def ordenar_valores(valores: list[int | float]) -> list[int | float]:
    """
    Ordena uma lista de números do menor para o maior usando o
    algoritmo Bubble Sort.

    Args:
        valores (list[int | float]): A lista de números a ser ordenada.

    Returns:
        list[int | float]: Uma nova lista com os valores ordenados.
    """
    lista_ordenada = valores[:]
    n = len(lista_ordenada)

    for i in range(n):
        for j in range(0, n - i - 1):
            if lista_ordenada[j] > lista_ordenada[j + 1]:
                lista_ordenada[j], lista_ordenada[j + 1] = (
                    lista_ordenada[j + 1],
                    lista_ordenada[j],
                )

    return lista_ordenada


dados_sensores = [64, 34, 25, 12, 22, 11, 90, 5.5]
dados_ordenados = ordenar_valores(dados_sensores)

print(f"Lista original: {dados_sensores}")
print(f"Lista ordenada: {dados_ordenados}")
