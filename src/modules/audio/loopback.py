import pyaudiowpatch as pyaudio
import wave


ARQUIVO = "teste_loopback.wav"
DURACAO = 10
CHUNK = 1024


def encontrar_loopback():
    """
    Encontra o primeiro dispositivo de loopback disponível.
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


def capturar_audio(dispositivo, duracao=DURACAO):
    """
    Captura o áudio reproduzido pelo computador
    utilizando um dispositivo WASAPI Loopback.
    """

    print()
    print(f"Iniciando captura por {duracao} segundos...")
    print("Reproduza algum áudio no computador.")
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

        print(f"Áudio salvo em: {ARQUIVO}")

        return ARQUIVO

    finally:
        audio.terminate()


if __name__ == "__main__":
    dispositivo = encontrar_loopback()

    if dispositivo:
        print()
        print("Informações do dispositivo:")
        print(f"Índice: {dispositivo['index']}")
        print(f"Nome: {dispositivo['name']}")
        print(f"Canais: {dispositivo['maxInputChannels']}")
        print(f"Sample Rate: {dispositivo['defaultSampleRate']}")

        capturar_audio(dispositivo, DURACAO)

    else:
        print()
        print("ERRO: nenhum dispositivo Loopback foi encontrado.")