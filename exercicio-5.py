def extrair_versao(nome_arquivo: str) -> str | None:
    """
    Extrai o número da versão de um nome de arquivo no formato "..._v[NUMERO]...".

    Args:
        nome_arquivo (str): O nome do arquivo a ser analisado.

    Returns:
        str | None: A string da versão se encontrada, caso contrário, None.
    """
    marcador = "_v"
    try:
        inicio_marcador = nome_arquivo.find(marcador)
        if inicio_marcador == -1:
            return None

        pos_inicio_versao = inicio_marcador + len(marcador)
        versao = ""
        for char in nome_arquivo[pos_inicio_versao:]:
            if char.isdigit():
                versao += char
            else:
                break
        return versao if versao else None
    except Exception:
        return None


def analisar_nome_arquivo(nome_arquivo: str) -> tuple[bool, bool, str | None]:
    """
    Verifica o formato e extrai a versão de um nome de arquivo.

    Args:
        nome_arquivo (str): O nome do arquivo.

    Returns:
        tuple[bool, bool, str | None]: Uma tupla contendo:
                                       - Se começa com "relat_".
                                       - Se contém "final".
                                       - A versão extraída.
    """
    comeca_com_relat = nome_arquivo.startswith("relat_")
    contem_final = nome_arquivo.find("final") != -1
    versao = extrair_versao(nome_arquivo)

    return comeca_com_relat, contem_final, versao


nome_arquivo = "relat_2024_final_v2.csv"
check_inicio, check_contem, versao_extraida = analisar_nome_arquivo(nome_arquivo)

print(f"Análise do Nome de Arquivo '{nome_arquivo}'")
print(f"Começa com 'relat_': {check_inicio}")
print(f"Contém 'final': {check_contem}")
print(f"Versão da base de dados: {versao_extraida}")
