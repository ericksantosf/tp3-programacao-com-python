def extrair_parametro_termo(url: str) -> str | None:
    """
    Extrai o valor do parâmetro 'termo' de uma URL.

    Não utiliza bibliotecas externas, apenas métodos de string.

    Args:
        url (str): A URL a ser analisada.

    Returns:
        str | None: O valor do parâmetro 'termo' se encontrado,
                    caso contrário, None.
    """
    try:
        query_string = url.split("?")[1]

        parametros = query_string.split("&")

        for param in parametros:
            chave, valor = param.split("=")
            if chave == "termo":
                return valor
    except IndexError:
        return None
    return None


def atualizar_url_e_extrair_parametro(
    url: str, termo_antigo: str, termo_novo: str
) -> tuple[str, str | None]:
    """
    Atualiza um termo em uma URL e extrai o novo termo para verificação.

    Args:
        url (str): A URL original.
        termo_antigo (str): O termo a ser substituído.
        termo_novo (str): O novo termo.

    Returns:
        tuple[str, str | None]: A nova URL e o valor do parâmetro 'termo' extraído dela.
    """
    url_atualizada = url.replace(termo_antigo, termo_novo)
    parametro_extraido = extrair_parametro_termo(url_atualizada)

    return url_atualizada, parametro_extraido


url = "https://sistema.exemplo.com/busca?termo=velho&ref=param"
nova_url, termo = atualizar_url_e_extrair_parametro(url, "velho", "novo")

print(f"URL Original: {url}")
print(f"URL Atualizada: {nova_url}")
print(f"Parâmetro 'termo' extraído da nova URL: {termo}")
