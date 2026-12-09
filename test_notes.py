from modules.ai_processor import AIProcessor


print(
    "Connecting to Gemini..."
)


ai_processor = AIProcessor()


sample_chunks = [
    """
    Lexical analysis is the first phase
    of a compiler. It converts a sequence
    of characters into tokens.

    Tokens can represent identifiers,
    keywords, operators and constants.

    Regular expressions can be used to
    describe patterns for tokens.

    The lexical analyzer reads the source
    program and produces a stream of tokens
    for the next phase of compilation.
    """
]


print(
    "Generating study notes..."
)


study_notes = ai_processor.generate_study_notes(
    sample_chunks
)


print("\n")
print("=" * 60)
print("AI GENERATED STUDY NOTES")
print("=" * 60)


for note in study_notes["notes"]:

    print(
        "\nTOPIC:",
        note.get("topic")
    )

    print(
        "\nEXPLANATION:"
    )

    print(
        note.get("explanation")
    )

    print(
        "\nIMPORTANT POINTS:"
    )

    for point in note.get(
        "important_points",
        []
    ):

        print(
            "-",
            point
        )

    print(
        "\nDEFINITIONS:"
    )

    for definition in note.get(
        "definitions",
        []
    ):

        print(
            "-",
            definition.get("term"),
            ":",
            definition.get("meaning")
        )

    print(
        "\nEXAMPLES:"
    )

    for example in note.get(
        "examples",
        []
    ):

        print(
            "-",
            example
        )


print("\n")
print("=" * 60)
print("OVERALL SUMMARY")
print("=" * 60)

print(
    study_notes["summary"]
)


print("\n")
print("=" * 60)
print("KEY TAKEAWAYS")
print("=" * 60)


for takeaway in study_notes[
    "key_takeaways"
]:

    print(
        "-",
        takeaway
    )