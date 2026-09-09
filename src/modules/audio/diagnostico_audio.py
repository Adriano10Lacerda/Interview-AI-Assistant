import wave
import numpy as np


ARQUIVO = "teste_audio.wav"


def analisar_audio():
    print("=" * 60)
    print("DIAGNÓSTICO DO ÁUDIO DO MICROFONE")
    print("=" * 60)
    print()

    with wave.open(ARQUIVO, "rb") as audio:
        canais = audio.getnchannels()
        sample_rate = audio.getframerate()
        largura = audio.getsampwidth()
        frames = audio.getnframes()

        dados = np.frombuffer(
            audio.readframes(frames),
            dtype=np.int16
        )

    dados_float = dados.astype(np.float32)

    pico = np.max(np.abs(dados_float))
    rms = np.sqrt(np.mean(dados_float ** 2))

    porcentagem_silencio = (
        np.mean(np.abs(dados_float) < 500) * 100
    )

    print(f"Arquivo: {ARQUIVO}")
    print(f"Canais: {canais}")
    print(f"Sample Rate: {sample_rate} Hz")
    print(f"Bits por amostra: {largura * 8}")
    print(f"Frames: {frames}")
    print(f"Duração: {frames / sample_rate:.2f} segundos")
    print()

    print("ANÁLISE DO SINAL")
    print("-" * 60)
    print(f"Pico máximo: {pico:.2f}")
    print(f"RMS: {rms:.2f}")
    print(f"Silêncio estimado: {porcentagem_silencio:.2f}%")
    print()

    if pico == 0:
        print("RESULTADO: áudio sem sinal.")

    elif porcentagem_silencio > 95:
        print("RESULTADO: muito silêncio no áudio.")

    elif porcentagem_silencio > 80:
        print("RESULTADO: sinal baixo/intermitente.")

    else:
        print("RESULTADO: sinal de áudio significativo.")

    print()
    print("=" * 60)


if __name__ == "__main__":
    analisar_audio()