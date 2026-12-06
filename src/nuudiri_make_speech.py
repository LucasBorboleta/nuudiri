"""
Transform text to speech for Nuudiri using Google Cloud Text-to-Speech (SSML + IPA).
Requires the environment variable GOOGLE_TTS_API_KEY to be set.

Nuudiri — a constructed language.
Copyright (C) 2015-2026 Lucas Borboleta <lucas.borboleta@free.fr>
License: Creative Commons BY-NC-SA 4.0 (or MIT for standalone code)
"""

import base64
import io
import os
import re
import sys
import time

import pydub
import requests


# Finnish WaveNet voice supporting SSML <phoneme>
VOICE_NAME = "fi-FI-Wavenet-B"
LANGUAGE_CODE = "fi-FI"
SPEAKING_RATE = 0.80  # 1.0 is normal speed; 0.85-0.95 is slightly slower
PITCH = 0.0           # Semitones, from -20.0 to +20.0

RETRYABLE_STATUS_CODES = {429, 500, 502, 503, 504}

TTS_ENDPOINT = "https://texttospeech.googleapis.com/v1/text:synthesize"

INPUT_FILES = [
    "nuudiri-random-sentences.txt",
    "nuudiri-random-m1-words.txt",
    "nuudiri-random-m2-words.txt",
    "nuudiri-random-m3-words.txt",
    "nuudiri-random-m4-words.txt",
]


def word_to_ipa(word, long_vowels=True):
    """
    Convert a single Nuudiri word into Finnish IPA.
    - long_vowels=True  : 'aa' -> 'ɑː' (long vowel)
    - long_vowels=False : 'aa' -> 'ɑʔɑ' (distinctly repeated vowel)
    """
    char_map = {
        "a": "ɑ",
        "e": "e",
        "i": "i",
        "o": "o",
        "u": "u",
        "v": "ʋ",
    }

    def _replace_double_vowel(match):
        vowel = char_map[match.group(1)]
        if long_vowels:
            return vowel + "ː"
        return vowel + "ʔ" + vowel

    converted = re.sub(r"([aeiou])\1", _replace_double_vowel, word.lower())
    ipa = "".join(char_map.get(ch, ch) for ch in converted)
    return "ˈ" + ipa


def sentence_to_ssml(sentence, long_vowels=True):
    """Build an SSML <speak> document with explicit IPA <phoneme> tags per word."""
    words = sentence.strip().rstrip(".").split()
    phoneme_tags = []

    for word in words:
        ipa = word_to_ipa(word, long_vowels=long_vowels)
        phoneme_tags.append(f'<phoneme alphabet="ipa" ph="{ipa}">{word}</phoneme>')

    return "<speak>" + " ".join(phoneme_tags) + "</speak>"


def post_with_retry(
    url: str,
    params: dict | None = None,
    payload: dict | None = None,
    max_retries: int = 3,
    base_delay: float = 1.0,
    timeout: float = 30.0,
) -> requests.Response:
    """Send a POST request with automatic retry on transient network or server errors."""
    for attempt in range(1, max_retries + 1):
        try:
            response = requests.post(url, params=params, json=payload, timeout=timeout)
            if response.status_code not in RETRYABLE_STATUS_CODES:
                return response

            error_msg = f"HTTP {response.status_code}"
        except requests.RequestException as exc:
            error_msg = str(exc)

        if attempt == max_retries:
            raise RuntimeError(
                f"Request failed after {max_retries} attempts: {error_msg}"
            )

        delay = base_delay * (2 ** (attempt - 1))  # 1s, 2s, 4s...
        print(
            f"Attempt {attempt}/{max_retries} failed ({error_msg}). "
            f"Retrying in {delay:.1f}s..."
        )
        time.sleep(delay)

    raise RuntimeError("Unreachable")


def synthesize_ssml_to_segment(api_key, ssml_text):
    """Call Google Cloud TTS REST API with SSML and return a pydub AudioSegment."""
    payload = {
        "input": {"ssml": ssml_text},
        "voice": {
            "languageCode": LANGUAGE_CODE,
            "name": VOICE_NAME,
        },
        "audioConfig": {
            "audioEncoding": "MP3",
            "speakingRate": SPEAKING_RATE,
            "pitch": PITCH,
        },
    }

    response = post_with_retry(
        TTS_ENDPOINT,
        params={"key": api_key},
        payload=payload,
        timeout=30.0,
    )
    if not response.ok:
        raise RuntimeError(f"Google Cloud TTS error {response.status_code}: {response.text}")

    audio_bytes = base64.b64decode(response.json()["audioContent"])
    return pydub.AudioSegment.from_mp3(io.BytesIO(audio_bytes))


def synthesize_file(api_key, input_path, begin_duration=500, breath_duration=1_000, long_vowels=True):
    """Read a .txt file line by line and export the matching .mp3 file."""
    output_path = os.path.splitext(input_path)[0] + ".mp3"
    print(f"\n--- {input_path} -> {output_path} ---")

    sentence_fragments = []
    with open(input_path, encoding="utf-8-sig") as text_stream:
        for line in text_stream:
            sentence = line.strip()
            if sentence.rstrip("."):
                sentence_fragments.append(sentence)

    all_audio = pydub.AudioSegment.silent(begin_duration)

    for sentence in sentence_fragments:
        ssml = sentence_to_ssml(sentence, long_vowels=long_vowels)
        print(sentence)

        audio = synthesize_ssml_to_segment(api_key, ssml)
        all_audio = all_audio.append(audio)

        silence = pydub.AudioSegment.silent(breath_duration)
        all_audio = all_audio.append(silence)

    with open(output_path, "wb") as output_stream:
        all_audio.export(output_stream, format="mp3")


def main():
    api_key = os.environ.get("GOOGLE_TTS_API_KEY", "").strip()
    if not api_key:
        raise EnvironmentError(
            "Missing GOOGLE_TTS_API_KEY environment variable. "
            "Set it before running: $env:GOOGLE_TTS_API_KEY='your_key'"
        )

    for input_file in INPUT_FILES:
        synthesize_file(
            api_key=api_key,
            input_path=input_file,
            begin_duration=500,
            breath_duration=1_000,
            long_vowels=True,
        )


if __name__ == "__main__":
    print()
    print("Hello")
    print()
    print(f"Python sys.version = {sys.version}")

    main()

    print()
    print("Bye")
    print()
