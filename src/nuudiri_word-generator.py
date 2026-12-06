#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""Generator of random words and sentences according to Nuudiri morphology rules.

Nuudiri — a constructed language.
Copyright (C) 2015-2026 Lucas Borboleta <lucas.borboleta@free.fr>
License: Creative Commons BY-NC-SA 4.0
"""

from pathlib import Path
import random

# -- General settings
OUTPUT_DIR = Path(".")  # Directory where output files will be written (e.g. Path("../sounds"))
MARKDOWN_FILENAME = "nuudiri-random-samples.md"
RANDOM_SEED = 1939      # Set an integer (e.g. 42) for reproducible output

WORD_COUNT = 20         # Number of random words per class (M1 to M4)
SENTENCE_COUNT = 40     # Number of random sentences
SENTENCE_LENGTHS = [1, 1, 2, 3, 5, 8]

# -- Phonological inventory (subset of Finnish)
V_SET = ["a", "e", "i", "o", "u"]
C_SET = ["d", "h", "j", "k", "l", "m", "n", "p", "r", "s", "t", "v"]

# -- Vowel subsets: back/dark (Va, Wa) and front/bright (Ve, We), short or long
VA_SET = ["a", "o", "u"]
VE_SET = ["e", "i"]
WA_SET = ["aa", "oo", "uu"]
WE_SET = ["ee", "ii"]

M1, M2, M3, M4 = "M1", "M2", "M3", "M4"

# -- Word class weights for random sentence generation
WORD_WEIGHTS = {
    M1: 40,
    M2: 50,
    M3: 15,
    M4: 5,
}

WEIGHTED_WORD_TYPES = [
    word_type
    for word_type, weight in WORD_WEIGHTS.items()
    for _ in range(weight)
]


def generate_m1() -> str:
    """Generate an M1 word: (C V)."""
    return random.choice(C_SET) + random.choice(V_SET)


def generate_m2() -> str:
    """Generate an M2 word: (C Vx Vy) (C Vy) with Vx Vy in {Va Ve, Ve Va}."""
    va = random.choice(VA_SET)
    ve = random.choice(VE_SET)
    if random.choice([0, 1]) == 0:
        return random.choice(C_SET) + va + ve + random.choice(C_SET) + ve
    return random.choice(C_SET) + ve + va + random.choice(C_SET) + va


def generate_m3() -> str:
    """Generate an M3 word: (C Wa) (C V) (C Va)."""
    return (
        random.choice(C_SET) + random.choice(WA_SET)
        + random.choice(C_SET) + random.choice(V_SET)
        + random.choice(C_SET) + random.choice(VA_SET)
    )


def generate_m4() -> str:
    """Generate an M4 word: (C We) (C V) (C V) (C Ve)."""
    return (
        random.choice(C_SET) + random.choice(WE_SET)
        + random.choice(C_SET) + random.choice(V_SET)
        + random.choice(C_SET) + random.choice(V_SET)
        + random.choice(C_SET) + random.choice(VE_SET)
    )


WORD_GENERATORS = {
    M1: generate_m1,
    M2: generate_m2,
    M3: generate_m3,
    M4: generate_m4,
}


def generate_sentence() -> str:
    """Generate a random sentence ending with a period."""
    word_count = random.choice(SENTENCE_LENGTHS)
    words = [
        WORD_GENERATORS[random.choice(WEIGHTED_WORD_TYPES)]()
        for _ in range(word_count)
    ]
    return " ".join(words) + "."


def build_markdown_lines(
    m1_words: list[str],
    m2_words: list[str],
    m3_words: list[str],
    m4_words: list[str],
    sentences: list[str],
) -> list[str]:
    """Build Markdown lines for random words table and random sentences list."""
    weights_str = " ; ".join(f"${k} = {v}$" for k, v in WORD_WEIGHTS.items())

    lines = [
        "## 4. Random word generation",
        "",
        "| $M1$ | $M2$ | $M3$ | $M4$ |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for w1, w2, w3, w4 in zip(m1_words, m2_words, m3_words, m4_words):
        lines.append(f"| {w1} | {w2} | {w3} | {w4} |")

    lines.extend([
        "",
        "## 5. Random sentence generation",
        "",
        f"Weights per word class: {weights_str}.",
        "",
    ])
    for idx, sentence in enumerate(sentences, start=1):
        lines.append(f"{idx}. {sentence}")

    return lines


def write_lines(filepath: Path, lines: list[str]) -> None:
    """Write a list of lines to a UTF-8 text file."""
    filepath.parent.mkdir(parents=True, exist_ok=True)
    filepath.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote: {filepath} ({len(lines)} lines)")


def main() -> None:
    if RANDOM_SEED is not None:
        random.seed(RANDOM_SEED)

    # 1. Generate random words and sentences
    m1_words = [generate_m1() for _ in range(WORD_COUNT)]
    m2_words = [generate_m2() for _ in range(WORD_COUNT)]
    m3_words = [generate_m3() for _ in range(WORD_COUNT)]
    m4_words = [generate_m4() for _ in range(WORD_COUNT)]
    sentences = [generate_sentence() for _ in range(SENTENCE_COUNT)]

    # 2. Export text files for nuudiri_make_speech.py
    write_lines(OUTPUT_DIR / "nuudiri-random-m1-words.txt", m1_words)
    write_lines(OUTPUT_DIR / "nuudiri-random-m2-words.txt", m2_words)
    write_lines(OUTPUT_DIR / "nuudiri-random-m3-words.txt", m3_words)
    write_lines(OUTPUT_DIR / "nuudiri-random-m4-words.txt", m4_words)
    write_lines(OUTPUT_DIR / "nuudiri-random-sentences.txt", sentences)

    # 3. Export Markdown tables and sentence list
    markdown_lines = build_markdown_lines(
        m1_words, m2_words, m3_words, m4_words, sentences
    )
    write_lines(OUTPUT_DIR / MARKDOWN_FILENAME, markdown_lines)


if __name__ == "__main__":
    main()
    
    