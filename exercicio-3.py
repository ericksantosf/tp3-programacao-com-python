def manipular_frase(frase: str) -> tuple[list[str], str]:
    """
    Converte uma frase em uma lista de palavras e a reconstrói com hífens.

    Args:
        frase (str): A frase a ser processada.

    Returns:
        tuple[list[str], str]: Uma tupla contendo a lista de palavras e a
                               frase com palavras unidas por hífens.
    """
    palavras = frase.split()
    frase_hifenizada = "-".join(palavras)

    return palavras, frase_hifenizada


frase = "código limpo melhora manutenção"
lista_palavras, frase_com_hifens = manipular_frase(frase)

print(f"Manipulação da Frase '{frase}'")
print(f"Frase convertida em lista: {lista_palavras}")
print(f"Frase reconstruída com hífens: {frase_com_hifens}")
