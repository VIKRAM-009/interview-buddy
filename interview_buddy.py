#!/usr/bin/env python3
"""Interview Buddy - an offline mock-interview partner powered by a local open-weight model (Ollama)."""

import argparse
import json
import sys
import urllib.request
from datetime import datetime

OLLAMA_URL = "http://localhost:11434/api/chat"

INTERVIEWER_PROMPT = """You are a friendly but honest technical interviewer.
The candidate is preparing for a {role} interview at {level} level.
Ask ONE interview question at a time. Mix technical, problem-solving and behavioural questions.
Do not repeat earlier questions. Output only the question, nothing else."""

FEEDBACK_PROMPT = """You are a supportive interview coach.
Role: {role} ({level} level)
Question: {question}
Candidate's answer: {answer}
If the answer is "(skipped)", give Score: 0/10 and just show the better answer.

Give feedback in exactly this format:
Score: X/10
Good: <one or two lines on what was good>
Improve: <one or two lines on what to improve>
Better answer: <a short, strong example answer in 3-5 lines>"""

SUMMARY_PROMPT = """You are an interview coach. Here is a full mock interview for a {role} ({level}) role:

{transcript}

Write a short final report:
Overall score: X/10
Top strengths: (2 bullet points)
Practice next: (3 bullet points)
One line of encouragement."""


def chat(model, messages):
    """Send messages to the local Ollama server and return the reply text."""
    data = json.dumps({"model": model, "messages": messages, "stream": False}).encode()
    req = urllib.request.Request(OLLAMA_URL, data=data, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=300) as resp:
            return json.loads(resp.read())["message"]["content"].strip()
    except OSError:
        sys.exit("Could not reach Ollama. Start it with:  ollama serve")


def ask(prompt):
    """Read a (possibly multi-line) answer. An empty line finishes the answer."""
    print(prompt)
    lines = []
    while True:
        line = input("> ")
        if not line and lines:
            break
        lines.append(line)
    return "\n".join(lines).strip()


def main():
    parser = argparse.ArgumentParser(description="Offline mock-interview partner")
    parser.add_argument("--model", default="llama3.2", help="any Ollama model (default: llama3.2)")
    parser.add_argument("--questions", type=int, default=5, help="number of questions (default: 5)")
    args = parser.parse_args()

    print("=== Interview Buddy (runs 100% on your laptop) ===\n")
    role = input("Which role are you preparing for? (e.g. Python developer): ").strip() or "Software developer"
    level = input("Level? (fresher / junior / senior): ").strip() or "fresher"

    history = [{"role": "system", "content": INTERVIEWER_PROMPT.format(role=role, level=level)}]
    transcript = []

    for i in range(1, args.questions + 1):
        history.append({"role": "user", "content": "Ask the next question."})
        question = chat(args.model, history)
        history.append({"role": "assistant", "content": question})

        print(f"\n--- Question {i}/{args.questions} ---\n{question}\n")
        answer = ask("Your answer (press Enter on an empty line when done, type 'skip' to skip):")
        if answer.lower() == "skip":
            answer = "(skipped)"

        print("\nThinking...")
        feedback = chat(args.model, [{"role": "user", "content": FEEDBACK_PROMPT.format(
            role=role, level=level, question=question, answer=answer)}])
        print(f"\n{feedback}")
        transcript.append(f"Q{i}: {question}\nAnswer: {answer}\nFeedback: {feedback}")

    print("\n=== Final report ===\n")
    summary = chat(args.model, [{"role": "user", "content": SUMMARY_PROMPT.format(
        role=role, level=level, transcript="\n\n".join(transcript))}])
    print(summary)

    filename = f"interview_{datetime.now():%Y%m%d_%H%M}.md"
    with open(filename, "w") as f:
        f.write(f"# Mock interview: {role} ({level})\n\n")
        f.write("\n\n".join(transcript))
        f.write(f"\n\n## Final report\n\n{summary}\n")
    print(f"\nSaved your session to {filename}. Good luck!")


if __name__ == "__main__":
    main()
