def mover_hanoi(n: int, origem: str, destino: str, suporte: str) -> None:
    """
    Resolve o problema da Torre de Hanói e imprime os movimentos.

    Esta função utiliza recursão para gerar a sequência de movimentos
    necessários para transferir 'n' discos de uma torre de origem para
    uma torre de destino, usando uma torre de suporte auxiliar,
    seguindo as regras clássicas do jogo.

    Args:
        n (int): O número de discos a serem movidos (deve ser >= 1).
        origem (str): O nome da torre de origem (ex: "A").
        destino (str): O nome da torre de destino (ex: "C").
        suporte (str): O nome da torre de suporte (ex: "B").

    Returns:
        None: A função não retorna nenhum valor. Seu efeito colateral é
              imprimir cada movimento necessário no console.
    """
    if n > 0:
        mover_hanoi(n - 1, origem, suporte, destino)

        print(f"Mover disco de {origem} para {destino}")

        mover_hanoi(n - 1, suporte, destino, origem)


mover_hanoi(3, "A", "C", "B")

print("\n--- Acessando a documentação da função ---")
help(mover_hanoi)
