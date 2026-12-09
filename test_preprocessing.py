from utils.text_utils import (
    clean_transcript,
    split_into_chunks,
    get_text_statistics
)


sample_text = """
Today we are going to discuss     compiler design.


Compiler design is an important topic in computer science.


We will discuss lexical analysis,
syntax analysis, and semantic analysis.
"""


print("=" * 50)
print("ORIGINAL TEXT")
print("=" * 50)

print(sample_text)


cleaned_text = clean_transcript(
    sample_text
)

print("\n")
print("=" * 50)
print("CLEANED TEXT")
print("=" * 50)

print(cleaned_text)


chunks = split_into_chunks(
    cleaned_text,
    max_words=10,
    overlap_words=3
)

print("\n")
print("=" * 50)
print("CHUNKS")
print("=" * 50)

for index, chunk in enumerate(
    chunks,
    start=1
):

    print(
        f"\nChunk {index}:"
    )

    print(chunk)


stats = get_text_statistics(
    cleaned_text
)

print("\n")
print("=" * 50)
print("STATISTICS")
print("=" * 50)

print(
    f"Characters: {stats['characters']}"
)

print(
    f"Words: {stats['words']}"
)

print(
    f"Lines: {stats['lines']}"
)