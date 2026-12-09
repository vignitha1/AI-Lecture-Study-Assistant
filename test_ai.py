from modules.ai_processor import AIProcessor


print(
    "Connecting to Gemini..."
)


ai_processor = AIProcessor()


sample_chunks = [
    """
    Lexical analysis is the first phase
    of a compiler. It converts a sequence
    of characters into tokens. Tokens can
    represent identifiers, keywords,
    operators and constants. Regular
    expressions are commonly used to
    describe token patterns.
    """
]


print(
    "Extracting topics..."
)


topics = ai_processor.extract_topics(
    sample_chunks
)


print("\nAI GENERATED TOPICS")
print("=" * 50)


for topic in topics:

    print(
        "\nMain Topic:",
        topic.get("main_topic")
    )

    print(
        "Subtopics:",
        topic.get("subtopics")
    )

    print(
        "Important Concepts:",
        topic.get(
            "important_concepts"
        )
    )

    print(
        "Keywords:",
        topic.get(
            "keywords"
        )
    )