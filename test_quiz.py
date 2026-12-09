from modules.ai_processor import AIProcessor


print("Connecting to Gemini...")

ai_processor = AIProcessor()


sample_chunks = [
    """
    Lexical analysis is the first phase of a compiler.
    It converts a sequence of characters into tokens.

    Tokens can represent identifiers, keywords,
    operators, and constants.

    Regular expressions can be used to describe
    patterns for tokens.

    The lexical analyzer reads the source program
    and produces a stream of tokens for the next
    phase of compilation.

    The main purpose of lexical analysis is to
    convert the character sequence of the source
    program into a sequence of tokens.
    """
]


print("Generating quiz...")

quiz = ai_processor.generate_quiz(
    sample_chunks,
    num_questions=5
)


print("\n")
print("=" * 60)
print("AI GENERATED QUIZ")
print("=" * 60)


for index, question in enumerate(
    quiz,
    start=1
):

    print(
        f"\nQ{index}. "
        f"{question.get('question', '')}"
    )

    options = question.get(
        "options",
        {}
    )

    print(
        "A.",
        options.get("A", "")
    )

    print(
        "B.",
        options.get("B", "")
    )

    print(
        "C.",
        options.get("C", "")
    )

    print(
        "D.",
        options.get("D", "")
    )

    print(
        "\nCorrect Answer:",
        question.get(
            "correct_answer",
            ""
        )
    )

    print(
        "Explanation:",
        question.get(
            "explanation",
            ""
        )
    )

    print(
        "Difficulty:",
        question.get(
            "difficulty",
            ""
        )
    )


print("\n")
print("=" * 60)
print(
    f"Total Questions Generated: {len(quiz)}"
)
print("=" * 60)