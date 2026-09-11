from src.modules.audio.capture import capturar_audio
from src.modules.transcription.transcriber import transcrever_audio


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


def iniciar_traducao():
    print()
    print("=" * 60)
    print("INICIANDO TRADUÇÃO")
    print("=" * 60)
    print()

    try:
        # 1. Captura o áudio pelo microfone
        arquivo_audio = capturar_audio()

        # 2. Transcreve o áudio
        texto = transcrever_audio(arquivo_audio)

        # 3. Mostra o resultado final
        print("=" * 60)
        print("RESULTADO FINAL")
        print("=" * 60)
        print()

        print("Pergunta identificada:")
        print()
        print(texto)
        print()

        print("=" * 60)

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