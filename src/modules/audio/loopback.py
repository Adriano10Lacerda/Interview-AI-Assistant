import pyaudiowpatch as pyaudio
import wave


ARQUIVO = "teste_loopback.wav"
DURACAO = 10
CHUNK = 1024


def encontrar_loopback():
    """
    Encontra o primeiro dispositivo WASAPI Loopback disponível.
    """

    audio = pyaudio.PyAudio()

    try:
        for dispositivo in audio.get_loopback_device_info_generator():
            print(
                f"{dispositivo['index']} - "
                f"{dispositivo['name']}"
            )

            return dispositivo

    finally:
        audio.terminate()

    return None


def capturar_audio_loopback(dispositivo, duracao=DURACAO):
    """
    Captura o áudio reproduzido pelo computador
    utilizando um dispositivo WASAPI Loopback.

    Retorna o caminho do arquivo WAV gerado.
    """

    if dispositivo is None:
        raise RuntimeError(
            "Nenhum dispositivo Loopback foi encontrado."
        )

    print()
    print("=" * 60)
    print("CAPTURA DE ÁUDIO DO SISTEMA")
    print("=" * 60)
    print()

    print(f"Dispositivo: {dispositivo['name']}")
    print(f"Índice: {dispositivo['index']}")
    print(f"Duração: {duracao} segundos")
    print(f"Sample Rate: {dispositivo['defaultSampleRate']} Hz")
    print(f"Canais: {dispositivo['maxInputChannels']}")
    print()

    print("Reproduza algum áudio no computador.")
    print("A captura começará agora.")
    print()

    audio = pyaudio.PyAudio()

    try:
        sample_rate = int(dispositivo["defaultSampleRate"])
        canais = dispositivo["maxInputChannels"]

        stream = audio.open(
            format=pyaudio.paInt16,
            channels=canais,
            rate=sample_rate,
            input=True,
            input_device_index=dispositivo["index"],
            frames_per_buffer=CHUNK
        )

        print("Captura iniciada.")

        frames = []

        total_blocos = int(
            sample_rate / CHUNK * duracao
        )

        for _ in range(total_blocos):
            dados = stream.read(
                CHUNK,
                exception_on_overflow=False
            )

            frames.append(dados)

        print("Captura finalizada.")

        stream.stop_stream()
        stream.close()

        with wave.open(ARQUIVO, "wb") as arquivo:
            arquivo.setnchannels(canais)
            arquivo.setsampwidth(
                audio.get_sample_size(pyaudio.paInt16)
            )
            arquivo.setframerate(sample_rate)
            arquivo.writeframes(b"".join(frames))

        print()
        print(f"Áudio salvo em: {ARQUIVO}")

        return ARQUIVO

    finally:
        audio.terminate()


def iniciar_captura_loopback():
    """
    Localiza automaticamente um dispositivo Loopback
    e inicia a captura do áudio do sistema.
    """

    dispositivo = encontrar_loopback()

    if dispositivo is None:
        raise RuntimeError(
            "Nenhum dispositivo WASAPI Loopback disponível."
        )

    return capturar_audio_loopback(
        dispositivo,
        DURACAO
    )


if __name__ == "__main__":
    try:
        arquivo = iniciar_captura_loopback()

        print()
        print("=" * 60)
        print("TESTE CONCLUÍDO")
        print("=" * 60)
        print()
        print(f"Arquivo gerado: {arquivo}")

    except Exception as erro:
        print()
        print("=" * 60)
        print("ERRO DURANTE A CAPTURA LOOPBACK")
        print("=" * 60)
        print()
        print(erro)