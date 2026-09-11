import sounddevice as sd


def listar_dispositivos():
    """
    Lista os dispositivos de áudio disponíveis no computador.
    """

    dispositivos = sd.query_devices()

    print("=" * 60)
    print("DISPOSITIVOS DE ÁUDIO")
    print("=" * 60)
    print()

    for indice, dispositivo in enumerate(dispositivos):
        entradas = dispositivo["max_input_channels"]
        saidas = dispositivo["max_output_channels"]

        print(
            f"{indice}: {dispositivo['name']} "
            f"| Entradas: {entradas} "
            f"| Saídas: {saidas}"
        )


if __name__ == "__main__":
    listar_dispositivos()