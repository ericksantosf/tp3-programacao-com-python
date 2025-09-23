def exibir_umidade(regiao: str, umidade: int) -> None:
    """
    Exibe a umidade de uma determinada região.

    Args:
        regiao (str): O nome da região.
        umidade (int): O valor percentual da umidade.

    Returns:
        None: A função não retorna valor, apenas imprime na tela.
    """
    print(f"A umidade na região {regiao} é de {umidade}%.")


exibir_umidade(umidade=72, regiao="Zona Norte")
