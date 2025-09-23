def _aplicar_cme(mensagem: str) -> str:
    """Função auxiliar para aplicar a Cifra Modular de Engenharia (CME)."""
    texto_cifrado = ""
    for i, char in enumerate(mensagem):
        if char == " ":
            texto_cifrado += " "
        else:
            codigo_ascii = ord(char)
            if i % 2 == 0:
                novo_codigo = codigo_ascii + 2
            else:
                novo_codigo = codigo_ascii - 1
            texto_cifrado += chr(novo_codigo)
    return texto_cifrado


def criptografar_cme(lista_pedidos: list[str], status: str = "Pendente") -> None:
    """
    Criptografa mensagens de status de pedidos usando a Cifra Modular de Engenharia.

    Para cada código de pedido na lista, a função formata uma mensagem de status
    e a imprime de forma criptografada.

    Args:
        lista_pedidos (list[str]): Uma lista de códigos de pedidos.
        status (str, optional): O status a ser incluído na mensagem.
                                O padrão é "Pendente".

    Returns:
        None: A função não retorna valor, apenas imprime na tela.
    """
    print(f"--- Criptografando com status: '{status}' ---")
    for codigo in lista_pedidos:
        mensagem = f"Pedido {codigo}: Status - {status}"
        mensagem_criptografada = _aplicar_cme(mensagem)
        print(mensagem_criptografada)


pedidos = ["A123", "B456", "C789"]

criptografar_cme(pedidos)
print()
criptografar_cme(pedidos, status="Enviado")
