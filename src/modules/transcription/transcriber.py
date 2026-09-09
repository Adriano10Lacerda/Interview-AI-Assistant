from faster_whisper import WhisperModel


MODELO = "small"


def transcrever_audio(caminho_audio):
    """
    Transcreve um arquivo de áudio usando
    o modelo Faster-Whisper localmente.
    """

    print("=" * 60)
    print("TRANSCRIÇÃO LOCAL DE ÁUDIO")
    print("=" * 60)
    print()
    print(f"Arquivo: {caminho_audio}")
    print(f"Modelo: {MODELO}")
    print()
    print("Carregando modelo...")
    print()

    modelo = WhisperModel(
        MODELO,
        device="cpu",
        compute_type="int8"
    )

    print("Modelo carregado.")
    print()
    print("Iniciando transcrição...")
    print()

    segmentos, informacoes = modelo.transcribe(
    caminho_audio,
    beam_size=5

    )

    textos = []

    for segmento in segmentos:
        textos.append(segmento.text)

    texto_final = " ".join(textos).strip()

    print("Transcrição concluída.")
    print()
    print("Texto identificado:")
    print("-" * 60)
    print(texto_final)
    print("-" * 60)
    print()

    return texto_final


if __name__ == "__main__":
    arquivo_teste = "teste_loopback.wav"

    try:
        transcrever_audio(arquivo_teste)

    except FileNotFoundError:
        print()
        print("ERRO: arquivo de áudio não encontrado.")

    except Exception as erro:
        print()
        print("ERRO AO REALIZAR A TRANSCRIÇÃO:")
        print(erro)