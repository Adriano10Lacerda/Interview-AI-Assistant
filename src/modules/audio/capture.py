import sounddevice as sd
import wave


DEVICE_ID = 9
DURACAO = 5
ARQUIVO = "teste_audio.wav"
SAMPLE_RATE = 48000
CANAIS = 1


def capturar_audio():
    print("=" * 60)
    print("TESTE DE CAPTURA DE ÁUDIO")
    print("=" * 60)

    print()
    print(f"Dispositivo: {DEVICE_ID}")
    print(f"Duração: {DURACAO} segundos")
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
        arquivo.setsampwidth(2)
        arquivo.setframerate(SAMPLE_RATE)
        arquivo.writeframes(audio.tobytes())

    print()
    print(f"Áudio salvo em: {ARQUIVO}")
    print("Captura finalizada.")


if __name__ == "__main__":
    capturar_audio()