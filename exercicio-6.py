def exibir_mensagem(operador: str) -> None:
    """
    Imprime uma mensagem de boas-vindas personalizada para um operador.

    Args:
        operador (str): O nome do operador a ser exibido na mensagem.

    Returns:
        None: A função não retorna valor, apenas imprime na tela.
    """
    print(f"Bom dia, {operador}. Sistema de Controle de Estoque Ativado")


nome_do_operador = "Ana"
exibir_mensagem(nome_do_operador)
