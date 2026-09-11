import sounddevice as sd
import wave


DEVICE_ID = 9
DURACAO = 10
ARQUIVO = "teste_audio.wav"
SAMPLE_RATE = 48000
CANAIS = 1
SAMPLE_WIDTH = 2


def capturar_audio():
    """
    Captura áudio do microfone e salva em um arquivo WAV.
    """

    print("=" * 60)
    print("CAPTURA DE ÁUDIO")
    print("=" * 60)
    print()

    print(f"Dispositivo: {DEVICE_ID}")
    print(f"Duração: {DURACAO} segundos")
    print(f"Sample Rate: {SAMPLE_RATE} Hz")
    print(f"Canais: {CANAIS}")
    print()

    print("Preparando captura...")
    print("Fale normalmente durante a gravação.")
    print()

    audio = sd.rec(
        int(DURACAO * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=CANAIS,
        dtype="int16",
        device=DEVICE_ID
    )

    sd.wait()

    with wave.open(ARQUIVO, "wb") as arquivo:
        arquivo.setnchannels(CANAIS)
        arquivo.setsampwidth(SAMPLE_WIDTH)
        arquivo.setframerate(SAMPLE_RATE)
        arquivo.writeframes(audio.tobytes())

    print()
    print(f"Áudio salvo em: {ARQUIVO}")
    print("Captura finalizada.")

    return ARQUIVO


if __name__ == "__main__":
    capturar_audio()