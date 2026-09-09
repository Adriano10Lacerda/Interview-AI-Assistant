import pyaudiowpatch as pyaudio
import wave


ARQUIVO = "teste_loopback.wav"
DURACAO = 10
CHUNK = 1024


def encontrar_loopback():
    audio = pyaudio.PyAudio()

    for dispositivo in audio.get_loopback_device_info_generator():
        print(
            f"{dispositivo['index']} - "
            f"{dispositivo['name']}"
        )

        audio.terminate()
        return dispositivo

    audio.terminate()
    return None


def capturar_audio(dispositivo, duracao=10):
    print()
    print(f"Iniciando captura por {duracao} segundos...")
    print("Reproduza algum áudio no computador.")
    print()

    audio = pyaudio.PyAudio()

    stream = audio.open(
        format=pyaudio.paInt16,
        channels=dispositivo["maxInputChannels"],
        rate=int(dispositivo["defaultSampleRate"]),
        input=True,
        input_device_index=dispositivo["index"],
        frames_per_buffer=CHUNK
    )

    print("Captura iniciada.")

    frames = []

    total_blocos = int(
        dispositivo["defaultSampleRate"]
        / CHUNK
        * duracao
    )

    for _ in range(total_blocos):
        dados = stream.read(CHUNK)
        frames.append(dados)

    print("Captura finalizada.")

    stream.stop_stream()
    stream.close()

    with wave.open(ARQUIVO, "wb") as arquivo:
        arquivo.setnchannels(dispositivo["maxInputChannels"])
        arquivo.setsampwidth(
            audio.get_sample_size(pyaudio.paInt16)
        )
        arquivo.setframerate(
            int(dispositivo["defaultSampleRate"])
        )
        arquivo.writeframes(b"".join(frames))

    audio.terminate()

    print(f"Áudio salvo em: {ARQUIVO}")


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