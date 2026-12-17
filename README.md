# 🎤 Interview Buddy

**An offline mock-interview partner that runs 100% on your laptop.**

Interview Buddy asks you interview questions for the role and level you choose, scores each answer, tells you what was good and what to improve, shows a stronger example answer, and finishes with a short report. It uses a local open-weight model through [Ollama](https://ollama.com), so there are no API keys, no cost and your answers never leave your machine.

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?logo=python&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-local%20LLM-white?logo=ollama&logoColor=black)
![No dependencies](https://img.shields.io/badge/dependencies-standard%20library%20only-2ea44f)

## ✨ Features

- **Role and level aware**: tell it "Python developer, fresher" or "Data scientist, senior" and the questions adapt.
- **Mixed questions**: technical, problem-solving and behavioural, with no repeats in a session.
- **Instant feedback** after every answer: a score out of 10, what was good, what to improve and a better example answer.
- **Final report** with an overall score, top strengths and what to practise next.
- **Session log**: every interview is saved as `interview_YYYYMMDD_HHMM.md` so you can review it later.
- **Skip** any question by typing `skip`.

## 🚀 Getting started

1. Install [Ollama](https://ollama.com/download) and pull a model:

   ```bash
   ollama pull llama3.2
   ollama serve        # if it isn't already running
   ```

2. Run Interview Buddy (Python 3.8+, no packages to install):

   ```bash
   python interview_buddy.py
   ```

### Options

| Flag | Default | Description |
| :--- | :--- | :--- |
| `--model` | `llama3.2` | Any model you have pulled in Ollama, e.g. `qwen2.5`, `mistral` |
| `--questions` | `5` | Number of questions in the session |

```bash
python interview_buddy.py --model qwen2.5 --questions 8
```

## 🧭 How it works

```
You pick role + level
        │
        ▼
Interviewer prompt ──► Ollama asks one question
        │
        ▼
You answer (empty line to finish)
        │
        ▼
Coach prompt ──► score, good, improve, better answer
        │   (repeat for each question)
        ▼
Summary prompt ──► final report ──► saved to interview_*.md
```

The script talks to Ollama's local chat API (`http://localhost:11434/api/chat`) using only the Python standard library.

## 🔒 Privacy

Everything runs locally. Your answers and the saved transcripts stay on your computer.
