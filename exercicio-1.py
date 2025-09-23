def extrair_info_por_indice(codigo: str) -> tuple[str, str, str]:
    """
    Extrai caracteres específicos de um código de produto usando indexação direta.

    Args:
        codigo (str): O código no formato "B12-8391-L5".

    Returns:
        tuple[str, str, str]: Uma tupla contendo o primeiro caractere do código,
                              o terceiro caractere do número de série e o
                              último caractere do lote.
    """
    primeiro_char = codigo[0]

    primeiro_hifen = codigo.find("-")
    terceiro_char_serie = codigo[primeiro_hifen + 3]

    ultimo_char_lote = codigo[-1]

    return primeiro_char, terceiro_char_serie, ultimo_char_lote


codigo = "B12-8391-L5"
categoria, serie, lote = extrair_info_por_indice(codigo)

print(f"Análise do Código {codigo}")
print(f"Primeiro caractere da string: '{categoria}'")
print(f"Terceiro caractere do número de série: '{serie}'")
print(f"Último caractere do lote: '{lote}'")
