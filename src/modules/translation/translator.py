import argostranslate.translate


IDIOMA_ORIGEM = "en"
IDIOMA_DESTINO = "pt"


def traduzir_texto(texto):
    """
    Traduz um texto do inglês para o português
    utilizando o Argos Translate localmente.
    """

    if not texto:
        return ""

    print("=" * 60)
    print("TRADUÇÃO")
    print("=" * 60)
    print()

    print("Texto original:")
    print(texto)
    print()

    print("Traduzindo...")

    texto_traduzido = argostranslate.translate.translate(
        texto,
        IDIOMA_ORIGEM,
        IDIOMA_DESTINO
    )

    print()
    print("Texto traduzido:")
    print(texto_traduzido)
    print()

    return texto_traduzido


if __name__ == "__main__":
    texto_teste = "Tell me about yourself and your experience in IT."

    try:
        resultado = traduzir_texto(texto_teste)

        print("=" * 60)
        print("RESULTADO DO TESTE")
        print("=" * 60)
        print()
        print(resultado)

    except Exception as erro:
        print()
        print("=" * 60)
        print("ERRO DURANTE A TRADUÇÃO")
        print("=" * 60)
        print()
        print(erro)