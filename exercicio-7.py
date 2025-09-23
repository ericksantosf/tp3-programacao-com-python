def registrar_sensor(sensor: str, valor: int | float) -> None:
    """
    Imprime uma mensagem formatada registrando a leitura de um sensor.

    Args:
        sensor (str): O nome/identificador do sensor.
        valor (int | float): O valor numérico registrado pelo sensor.

    Returns:
        None: A função não retorna valor, apenas imprime na tela.
    """
    print(f"Sensor {sensor} registrou {valor} unidades.")


meu_nome = "Erick"
minha_idade = 24
registrar_sensor(meu_nome + "sensor", minha_idade)
