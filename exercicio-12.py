def _limpar_codigo(codigo_sujo: str) -> str:
    """Função auxiliar que remove caracteres não alfanuméricos de uma string."""
    codigo_limpo = ""
    for char in codigo_sujo:
        if char.isalnum():
            codigo_limpo += char
    return codigo_limpo


def extrair_codigos(mensagem: str) -> list[str]:
    """
    Extrai e limpa códigos técnicos de uma mensagem formatada.

    A função varre a mensagem em busca de substrings delimitadas
    por '@' e '#', extrai o conteúdo, remove quaisquer caracteres
    não alfanuméricos e retorna uma lista de códigos válidos.

    Args:
        mensagem (str): A string de entrada contendo os códigos.

    Returns:
        list[str]: Uma lista com os códigos limpos e extraídos.
    """
    codigos_extraidos = []
    posicao_atual = 0

    while True:
        inicio = mensagem.find("@", posicao_atual)
        if inicio == -1:
            break

        fim = mensagem.find("#", inicio + 1)
        if fim == -1:
            break

        codigo_bruto = mensagem[inicio + 1 : fim]

        codigo_limpo = _limpar_codigo(codigo_bruto)
        if codigo_limpo:
            codigos_extraidos.append(codigo_limpo)

        posicao_atual = fim + 1

    return codigos_extraidos


mensagem = (
    "Sensor detectado: @A1B2C3# fora de faixa. Erro: @ 9X # ignorado. Validação: @99Z#"
)
codigos = extrair_codigos(mensagem)

print(f"Mensagem original: '{mensagem}'")
print(f"Códigos extraídos e limpos: {codigos}")
