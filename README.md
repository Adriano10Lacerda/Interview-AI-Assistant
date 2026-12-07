# Interview AI Assistant

[Português](README.pt-BR.md) · English

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?style=flat&logo=windows&logoColor=white)
![Status](https://img.shields.io/badge/Status-In_development-orange?style=flat)
![License](https://img.shields.io/badge/License-MIT-green?style=flat)

A command-line assistant for practicing job interviews in English. It captures the interviewer's audio, transcribes it **locally** with Whisper, translates it into Portuguese and suggests possible answers.

Everything runs on your machine: no audio or text is sent to external services.

---

## How it works

```text
Microphone or system audio (loopback)
              │
              ▼
   Transcription (faster-whisper)       English speech → English text
              │
              ▼
   Translation (Argos Translate)        English → Portuguese, offline
              │
              ▼
   Answer suggestions                   options in English + Portuguese
```

## Features

- **Two audio sources:** microphone, or the computer's own audio through WASAPI loopback, which is useful for video calls.
- **Local transcription** with [faster-whisper](https://github.com/SYSTRAN/faster-whisper).
- **Offline translation** from English to Portuguese with [Argos Translate](https://github.com/argosopentech/argos-translate).
- **Answer suggestions** in several styles (professional, simple, short).
- **Audio diagnostics** to list devices and check recording levels.

> **Current version:** answer suggestions come from local templates that validate the end-to-end flow. Integration with an AI model to generate answers is on the roadmap.

## Tech stack

| Area | Library |
|---|---|
| Audio capture | `sounddevice`, `PyAudioWPatch` (WASAPI loopback) |
| Transcription | `faster-whisper` |
| Translation | `argostranslate` |
| Audio analysis | `numpy` |
| Terminal UI | `colorama` |

## Getting started

**Requirements:** Windows 10/11 and Python 3.10 or later.

```bash
git clone https://github.com/Adriano10Lacerda/Interview-AI-Assistant.git
cd Interview-AI-Assistant

python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Install the English → Portuguese translation package (one time only):

```bash
argospm update
argospm install translate-en_pt
```

Run from the project root:

```bash
python -m src.main
```

On first run, faster-whisper downloads the transcription model, so it may take a few minutes.

## Project structure

```text
Interview-AI-Assistant/
├── src/
│   ├── main.py                      # Menu and main flow
│   └── modules/
│       ├── audio/                   # Microphone, loopback, devices, diagnostics
│       ├── transcription/           # faster-whisper
│       ├── translation/             # Argos Translate
│       └── answer/                  # Answer suggestions
├── requirements.txt
└── README.md
```

## Roadmap

- [x] Microphone and system-audio capture
- [x] Local transcription
- [x] Offline translation (EN → PT)
- [x] Answer suggestion flow
- [ ] AI-generated answers based on the question and my profile
- [ ] Continuous, real-time listening
- [ ] Session history
- [ ] Graphical interface

## Author

**Adriano Felix Lacerda**: [GitHub](https://github.com/Adriano10Lacerda)

## License

Distributed under the MIT License. See [LICENSE](LICENSE).
