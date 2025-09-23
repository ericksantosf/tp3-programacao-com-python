def extrair_partes_com_slicing(codigo_sensor: str) -> tuple[str, str, str]:
    """
    Extrai segmentos específicos de um código de sensor usando slicing.

    Args:
        codigo_sensor (str): O código no formato "MON2023-RN456-P01".

    Returns:
        tuple[str, str, str]: Uma tupla contendo o ano, o segmento
                              intermediário e os dois últimos caracteres.
    """
    ano = codigo_sensor[3:7]

    primeiro_hifen = codigo_sensor.find("-")
    segundo_hifen = codigo_sensor.rfind("-")
    segmento_intermediario = codigo_sensor[primeiro_hifen + 1 : segundo_hifen]

    unidade_inventariada = codigo_sensor[-2:]

    return ano, segmento_intermediario, unidade_inventariada


codigo_sensor = "MON2023-RN456-P01"
ano_ext, seg_ext, unidade_ext = extrair_partes_com_slicing(codigo_sensor)

print(f"Análise do Código '{codigo_sensor}'")
print(f"Ano extraído: {ano_ext}")
print(f"Segmento intermediário: {seg_ext}")
print(f"Unidade inventariada: {unidade_ext}")
