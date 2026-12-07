# Interview AI Assistant

Português · [English](README.md)

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Plataforma-Windows-0078D6?style=flat&logo=windows&logoColor=white)
![Status](https://img.shields.io/badge/Status-Em_desenvolvimento-orange?style=flat)
![License](https://img.shields.io/badge/Licen%C3%A7a-MIT-green?style=flat)

Assistente de linha de comando para treinar entrevistas de emprego em inglês. Ele captura o áudio do entrevistador, transcreve **localmente** com Whisper, traduz para o português e sugere possíveis respostas.

Tudo roda na sua máquina: nenhum áudio ou texto é enviado a serviços externos.

---

## Como funciona

```text
Microfone ou áudio do sistema (loopback)
              │
              ▼
   Transcrição (faster-whisper)         fala em inglês → texto em inglês
              │
              ▼
   Tradução (Argos Translate)           inglês → português, offline
              │
              ▼
   Sugestões de resposta                opções em inglês + português
```

## Funcionalidades

- **Duas fontes de áudio:** microfone, ou o próprio áudio do computador via loopback WASAPI, útil em chamadas de vídeo.
- **Transcrição local** com [faster-whisper](https://github.com/SYSTRAN/faster-whisper).
- **Tradução offline** de inglês para português com [Argos Translate](https://github.com/argosopentech/argos-translate).
- **Sugestões de resposta** em vários estilos (profissional, simples, curta).
- **Diagnóstico de áudio** para listar dispositivos e verificar o nível da gravação.

> **Versão atual:** as sugestões de resposta vêm de modelos locais que validam o fluxo de ponta a ponta. A integração com um modelo de IA para gerar respostas está no roadmap.

## Tecnologias

| Área | Biblioteca |
|---|---|
| Captura de áudio | `sounddevice`, `PyAudioWPatch` (loopback WASAPI) |
| Transcrição | `faster-whisper` |
| Tradução | `argostranslate` |
| Análise de áudio | `numpy` |
| Interface no terminal | `colorama` |

## Como executar

**Requisitos:** Windows 10/11 e Python 3.10 ou superior.

```bash
git clone https://github.com/Adriano10Lacerda/Interview-AI-Assistant.git
cd Interview-AI-Assistant

python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Instale o pacote de tradução inglês → português (apenas uma vez):

```bash
argospm update
argospm install translate-en_pt
```

Execute a partir da raiz do projeto:

```bash
python -m src.main
```

Na primeira execução, o faster-whisper baixa o modelo de transcrição, então pode levar alguns minutos.

## Estrutura do projeto

```text
Interview-AI-Assistant/
├── src/
│   ├── main.py                      # Menu e fluxo principal
│   └── modules/
│       ├── audio/                   # Microfone, loopback, dispositivos, diagnóstico
│       ├── transcription/           # faster-whisper
│       ├── translation/             # Argos Translate
│       └── answer/                  # Sugestões de resposta
├── requirements.txt
└── README.md
```

## Roadmap

- [x] Captura de microfone e áudio do sistema
- [x] Transcrição local
- [x] Tradução offline (EN → PT)
- [x] Fluxo de sugestão de respostas
- [ ] Respostas geradas por IA com base na pergunta e no meu perfil
- [ ] Escuta contínua em tempo real
- [ ] Histórico de sessões
- [ ] Interface gráfica

## Autor

**Adriano Felix Lacerda**: [GitHub](https://github.com/Adriano10Lacerda)

## Licença

Distribuído sob a licença MIT. Veja [LICENSE](LICENSE).
