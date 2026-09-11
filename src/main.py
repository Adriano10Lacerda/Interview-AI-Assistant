from src.modules.audio.capture import capturar_audio
from src.modules.audio.loopback import iniciar_captura_loopback
from src.modules.transcription.transcriber import transcrever_audio
from src.modules.translation.translator import traduzir_texto
from src.modules.answer.answer_generator import (
    gerar_respostas,
    exibir_respostas
)


def mostrar_menu():
    print("=" * 45)
    print("    Interview AI Assistant")
    print("=" * 45)
    print()

    print("1 - Iniciar Tradução")
    print("2 - Configurações")
    print("3 - Histórico")
    print("4 - Sobre")
    print("5 - Sair")
    print()


def escolher_fonte_audio():
    """
    Permite escolher a fonte de áudio utilizada
    pelo assistente.
    """

    while True:
        print()
        print("=" * 45)
        print("FONTE DE ÁUDIO")
        print("=" * 45)
        print()

        print("1 - Microfone")
        print("2 - Áudio do sistema (Loopback)")
        print("3 - Voltar")
        print()

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            return capturar_audio()

        elif opcao == "2":
            return iniciar_captura_loopback()

        elif opcao == "3":
            return None

        else:
            print()
            print("Opção inválida!")


def iniciar_traducao():
    print()
    print("=" * 60)
    print("INICIANDO TRADUÇÃO")
    print("=" * 60)
    print()

    try:
        # 1. Escolhe e captura a fonte de áudio
        arquivo_audio = escolher_fonte_audio()

        # Usuário escolheu voltar
        if arquivo_audio is None:
            return

        # 2. Transcreve o áudio
        texto_original = transcrever_audio(arquivo_audio)

        # 3. Traduz o texto para português
        texto_traduzido = traduzir_texto(texto_original)

        # 4. Gera possíveis respostas
        respostas = gerar_respostas(texto_original)

        # 5. Mostra o resultado final
        print("=" * 60)
        print("RESULTADO FINAL")
        print("=" * 60)
        print()

        print("Pergunta identificada:")
        print()
        print(texto_original)
        print()

        print("Tradução:")
        print()
        print(texto_traduzido)
        print()

        # 6. Mostra as possíveis respostas
        exibir_respostas(
            texto_original,
            respostas
        )

    except Exception as erro:
        print()
        print("=" * 60)
        print("ERRO DURANTE O PROCESSAMENTO")
        print("=" * 60)
        print()
        print(erro)
        print()


def configuracoes():
    print("\nVocê escolheu Configurações.")


def historico():
    print("\nVocê escolheu Histórico.")


def sobre():
    print("\nVocê escolheu Sobre.")


def processar_opcao(opcao):
    if opcao == "1":
        iniciar_traducao()

    elif opcao == "2":
        configuracoes()

    elif opcao == "3":
        historico()

    elif opcao == "4":
        sobre()

    elif opcao == "5":
        print("\nEncerrando o programa...")

    else:
        print("\nOpção Inválida!")


def main():
    opcao = "0"

    while opcao != "5":
        mostrar_menu()

        opcao = input("Escolha uma opção: ")

        processar_opcao(opcao)


if __name__ == "__main__":
    main()