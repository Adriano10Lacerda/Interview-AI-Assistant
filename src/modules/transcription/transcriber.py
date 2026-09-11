from faster_whisper import WhisperModel


MODELO = "medium"
IDIOMA = "en"
DEVICE = "cpu"
COMPUTE_TYPE = "int8"
BEAM_SIZE = 5


def carregar_modelo():
    """
    Carrega o modelo Faster-Whisper.
    """

    print("Carregando modelo de transcrição...")
    print(f"Modelo: {MODELO}")
    print()

    modelo = WhisperModel(
        MODELO,
        device=DEVICE,
        compute_type=COMPUTE_TYPE
    )

    print("Modelo de transcrição carregado.")
    print()

    return modelo


modelo = carregar_modelo()


def transcrever_audio(caminho_audio):
    """
    Transcreve um arquivo de áudio usando
    o modelo Faster-Whisper carregado.
    """

    print("=" * 60)
    print("TRANSCRIÇÃO DE ÁUDIO")
    print("=" * 60)
    print()
    print(f"Arquivo: {caminho_audio}")
    print(f"Idioma: {IDIOMA}")
    print()

    print("Iniciando transcrição...")
    print()

    segmentos, informacoes = modelo.transcribe(
        caminho_audio,
        language=IDIOMA,
        beam_size=BEAM_SIZE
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
    arquivo_teste = "teste_audio.wav"

    try:
        transcrever_audio(arquivo_teste)

    except FileNotFoundError:
        print()
        print("ERRO: arquivo de áudio não encontrado.")

    except Exception as erro:
        print()
        print("ERRO AO REALIZAR A TRANSCRIÇÃO:")
        print(erro)