def gerar_respostas(pergunta, quantidade=5):
    """
    Gera opções de resposta para uma pergunta de entrevista.

    Nesta primeira versão, as respostas são estruturadas
    localmente para validar o fluxo do sistema.
    """

    if not pergunta:
        return []

    respostas = [
        {
            "tipo": "Resposta profissional",
            "ingles": (
                "I have several years of experience in IT support "
                "and infrastructure."
            ),
            "portugues": (
                "Tenho vários anos de experiência em suporte de TI "
                "e infraestrutura."
            )
        },
        {
            "tipo": "Resposta simples",
            "ingles": (
                "I work in IT support and I have experience "
                "with infrastructure."
            ),
            "portugues": (
                "Trabalho com suporte de TI e tenho experiência "
                "com infraestrutura."
            )
        },
        {
            "tipo": "Resposta curta",
            "ingles": (
                "I have experience in IT support and infrastructure."
            ),
            "portugues": (
                "Tenho experiência em suporte de TI e infraestrutura."
            )
        },
        {
            "tipo": "Resposta intermediária",
            "ingles": (
                "I have several years of experience in IT support. "
                "My experience includes troubleshooting, infrastructure, "
                "Microsoft technologies, and user support."
            ),
            "portugues": (
                "Tenho vários anos de experiência em suporte de TI. "
                "Minha experiência inclui solução de problemas, "
                "infraestrutura, tecnologias Microsoft e suporte aos usuários."
            )
        },
        {
            "tipo": "Resposta completa",
            "ingles": (
                "I work in IT support and infrastructure, where I help "
                "users solve technical problems and maintain IT services. "
                "I also have experience with Microsoft technologies, "
                "Active Directory, cloud computing, and automation."
            ),
            "portugues": (
                "Trabalho com suporte de TI e infraestrutura, onde ajudo "
                "os usuários a resolver problemas técnicos e manter os "
                "serviços de TI. Também tenho experiência com tecnologias "
                "Microsoft, Active Directory, computação em nuvem e automação."
            )
        }
    ]

    return respostas[:quantidade]


def exibir_respostas(pergunta, respostas):
    """
    Exibe as opções de resposta em inglês
    e suas respectivas traduções em português.
    """

    print("=" * 60)
    print("POSSÍVEIS RESPOSTAS")
    print("=" * 60)
    print()

    print("Pergunta:")
    print(pergunta)
    print()

    for indice, resposta in enumerate(respostas, start=1):

        print(f"{indice} - {resposta['tipo']}")
        print()

        print("🇺🇸 Inglês:")
        print(resposta["ingles"])
        print()

        print("🇧🇷 Português:")
        print(resposta["portugues"])
        print()

        print("-" * 60)


if __name__ == "__main__":

    pergunta_teste = (
        "Tell me about yourself and your experience in IT."
    )

    try:

        respostas = gerar_respostas(pergunta_teste)

        exibir_respostas(
            pergunta_teste,
            respostas
        )

    except Exception as erro:

        print()
        print("=" * 60)
        print("ERRO AO GERAR RESPOSTAS")
        print("=" * 60)
        print()
        print(erro)