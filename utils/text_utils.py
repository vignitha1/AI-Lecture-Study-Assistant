import re


def normalize_whitespace(text):
    """
    Normalize unnecessary whitespace while
    preserving the actual lecture content.
    """

    if not text:
        return ""

    text = re.sub(r"[ \t]+", " ", text)

    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def clean_transcript(text):
    """
    Clean a transcript without aggressively
    removing information.

    The goal is to improve readability while
    preserving important lecture content.
    """

    if not text:
        return ""

    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    text = normalize_whitespace(text)

    return text


def split_into_chunks(
    text,
    max_words=700,
    overlap_words=100
):
    """
    Split long transcripts into overlapping
    chunks for downstream AI processing.

    Overlap helps preserve context between
    neighboring chunks.
    """

    if not text:
        return []

    words = text.split()

    if len(words) <= max_words:
        return [text]

    chunks = []

    start = 0

    while start < len(words):

        end = min(
            start + max_words,
            len(words)
        )

        chunk = " ".join(
            words[start:end]
        )

        chunks.append(chunk)

        if end >= len(words):
            break

        start = end - overlap_words

        if start < 0:
            start = 0

    return chunks


def get_text_statistics(text):
    """
    Return basic statistics about transcript text.
    """

    if not text:
        return {
            "characters": 0,
            "words": 0,
            "lines": 0
        }

    return {
        "characters": len(text),
        "words": len(text.split()),
        "lines": len(
            text.splitlines()
        )
    }