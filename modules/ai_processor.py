import os
import json

from dotenv import load_dotenv
from google import genai


load_dotenv()


class AIProcessor:
    """
    Handles AI-based processing of lecture transcripts.
    """

    def __init__(self):

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY is missing from the .env file."
            )

        self.client = genai.Client(
            api_key=api_key
        )

        self.model_name = "gemini-3.5-flash-lite"

    # ==================================================
    # TOPIC EXTRACTION
    # ==================================================

    def extract_topics(self, transcript_chunks):
        """
        Extract topics, subtopics, concepts,
        and keywords from transcript chunks.
        """

        if not transcript_chunks:
            return []

        all_topics = []

        for index, chunk in enumerate(
            transcript_chunks,
            start=1
        ):

            if not chunk or not chunk.strip():
                print(
                    f"Skipping empty chunk {index}..."
                )
                continue

            prompt = f"""
You are an AI academic study assistant.

Analyze the following lecture transcript chunk.

Extract the important academic topics and
organize them clearly.

Return ONLY valid JSON.

Required JSON format:

{{
    "topics": [
        {{
            "main_topic": "Main topic name",
            "subtopics": [
                "Subtopic 1",
                "Subtopic 2"
            ],
            "important_concepts": [
                "Concept 1",
                "Concept 2"
            ],
            "keywords": [
                "Keyword 1",
                "Keyword 2"
            ]
        }}
    ]
}}

Rules:
- Extract only topics supported by the transcript.
- Do not invent unrelated topics.
- Avoid duplicate topics.
- Keep topic names concise.
- Include important technical terms.
- If the transcript contains academic information,
  return at least one topic.
- Do not write explanations outside the JSON.

Lecture transcript chunk:

{chunk}
"""

            print(
                f"Processing chunk {index}..."
            )

            try:

                response = (
                    self.client.models.generate_content(
                        model=self.model_name,
                        contents=prompt
                    )
                )

                response_text = (
                    response.text.strip()
                    if response.text
                    else ""
                )

                print(
                    f"Gemini response received for chunk {index}."
                )

                if not response_text:

                    print(
                        f"Empty Gemini response for chunk {index}."
                    )

                    continue

                print(
                    f"Raw response for chunk {index}:"
                )

                print(
                    response_text[:2000]
                )

                response_text = (
                    self._clean_json_response(
                        response_text
                    )
                )

                print(
                    f"Cleaned response for chunk {index}:"
                )

                print(
                    response_text[:2000]
                )

                result = json.loads(
                    response_text
                )

                topics = result.get(
                    "topics",
                    []
                )

                if not isinstance(
                    topics,
                    list
                ):

                    print(
                        f"Invalid topics format in chunk {index}."
                    )

                    continue

                print(
                    f"Found {len(topics)} topic(s) "
                    f"in chunk {index}."
                )

                all_topics.extend(
                    topics
                )

            except json.JSONDecodeError as error:

                print(
                    f"JSON parsing failed for chunk {index}:"
                )

                print(
                    error
                )

                print(
                    "Response that could not be parsed:"
                )

                print(
                    response_text[:3000]
                )

                continue

            except Exception as error:

                print(
                    f"Topic extraction failed "
                    f"for chunk {index}:"
                )

                print(
                    repr(error)
                )

                raise

        print(
            f"Total topics before removing duplicates: "
            f"{len(all_topics)}"
        )

        final_topics = (
            self._remove_duplicate_topics(
                all_topics
            )
        )

        print(
            f"Final topics after removing duplicates: "
            f"{len(final_topics)}"
        )

        return final_topics

    # ==================================================
    # STUDY NOTES
    # ==================================================

    def generate_study_notes(
        self,
        transcript_chunks
    ):
        """
        Generate detailed study notes from
        lecture transcript chunks.
        """

        if not transcript_chunks:

            return {
                "notes": [],
                "summary": "",
                "key_takeaways": []
            }

        all_notes = []

        for index, chunk in enumerate(
            transcript_chunks,
            start=1
        ):

            prompt = f"""
You are an AI academic study assistant.

Create clear and useful study notes from
the following lecture transcript.

The notes are for a college student preparing
for exams.

Return ONLY valid JSON.

Required JSON format:

{{
    "notes": [
        {{
            "topic": "Topic name",
            "explanation": "Clear explanation of the topic.",
            "important_points": [
                "Important point 1",
                "Important point 2"
            ],
            "definitions": [
                {{
                    "term": "Technical term",
                    "meaning": "Simple definition"
                }}
            ],
            "examples": [
                "Example from the lecture"
            ]
        }}
    ],
    "summary": "Short overall summary of this lecture section.",
    "key_takeaways": [
        "Key takeaway 1",
        "Key takeaway 2"
    ]
}}

Rules:

1. Use ONLY information supported by the lecture.
2. Do not invent facts that are not present.
3. Keep explanations clear and student-friendly.
4. Preserve important technical terminology.
5. Include definitions only when the transcript
   provides or clearly explains the term.
6. Include examples only when they are present
   or clearly described in the lecture.
7. Organize information topic-wise.
8. Avoid unnecessary repetition.
9. Make the notes useful for exam preparation.
10. Return ONLY JSON. Do not use Markdown outside JSON.

Lecture transcript chunk:

{chunk}
"""

            print(
                f"Generating notes for chunk {index}..."
            )

            response = (
                self.client.models.generate_content(
                    model=self.model_name,
                    contents=prompt
                )
            )

            response_text = response.text.strip()

            response_text = self._clean_json_response(
                response_text
            )

            try:

                result = json.loads(
                    response_text
                )

                notes = result.get(
                    "notes",
                    []
                )

                all_notes.extend(
                    notes
                )

            except json.JSONDecodeError:

                print(
                    "Warning: Gemini returned invalid "
                    "JSON for study notes."
                )

                print(
                    response_text
                )

                continue

        summary, key_takeaways = (
            self._generate_final_summary(
                all_notes
            )
        )

        return {
            "notes": all_notes,
            "summary": summary,
            "key_takeaways": key_takeaways
        }

    # ==================================================
    # FINAL SUMMARY
    # ==================================================

    def _generate_final_summary(
        self,
        notes
    ):
        """
        Generate a concise summary and
        key takeaways from extracted notes.
        """

        if not notes:

            return "", []

        notes_text = json.dumps(
            notes,
            ensure_ascii=False
        )

        prompt = f"""
You are an AI academic study assistant.

Based ONLY on the following extracted lecture
notes, create:

1. A concise overall summary.
2. A list of important key takeaways.

Return ONLY valid JSON.

Required format:

{{
    "summary": "Overall lecture summary",
    "key_takeaways": [
        "Key takeaway 1",
        "Key takeaway 2",
        "Key takeaway 3"
    ]
}}

Rules:
- Do not add information not contained in the notes.
- Keep the summary clear and useful for revision.
- Key takeaways should be concise.
- Return ONLY JSON.

Extracted lecture notes:

{notes_text}
"""

        try:

            response = (
                self.client.models.generate_content(
                    model=self.model_name,
                    contents=prompt
                )
            )

            response_text = response.text.strip()

            response_text = self._clean_json_response(
                response_text
            )

            result = json.loads(
                response_text
            )

            return (
                result.get(
                    "summary",
                    ""
                ),
                result.get(
                    "key_takeaways",
                    []
                )
            )

        except Exception as error:

            print(
                "Summary generation error:",
                error
            )

            return "", []

    # ==================================================
    # CLEAN JSON RESPONSE
    # ==================================================

    def _clean_json_response(
        self,
        response_text
    ):
        """
        Remove Markdown code fences from
        Gemini JSON responses.
        """

        if response_text.startswith(
            "```json"
        ):

            response_text = response_text[7:]

        elif response_text.startswith(
            "```"
        ):

            response_text = response_text[3:]

        if response_text.endswith(
            "```"
        ):

            response_text = response_text[:-3]

        return response_text.strip()

   

        # ==================================================
    # QUIZ GENERATOR
    # ==================================================

    def generate_quiz(
        self,
        transcript_chunks,
        num_questions=5
    ):
        """
        Generate exam-style MCQ questions
        from lecture transcript chunks.
        """

        if not transcript_chunks:
            return []

        # Combine chunks for quiz generation.
        # Keeping the input together helps Gemini
        # avoid repeating questions from each chunk.

        combined_transcript = "\n\n".join(
            transcript_chunks
        )

        prompt = f"""
You are an AI academic quiz generator.

Create {num_questions} exam-oriented
multiple-choice questions from the lecture
transcript below.

Return ONLY valid JSON.

Required JSON format:

{{
    "quiz": [
        {{
            "question": "Question text",
            "options": {{
                "A": "Option A",
                "B": "Option B",
                "C": "Option C",
                "D": "Option D"
            }},
            "correct_answer": "B",
            "explanation": "Short explanation of why B is correct.",
            "difficulty": "Easy"
        }}
    ]
}}

Rules:

1. Use ONLY information supported by the lecture.
2. Do not invent facts that are not present.
3. Create exactly {num_questions} questions.
4. Each question must have exactly four options.
5. Only ONE option must be correct.
6. The correct_answer must be exactly A, B, C, or D.
7. Include a short explanation for every answer.
8. Use a mixture of Easy, Medium, and Hard questions
   when the lecture contains enough information.
9. Avoid duplicate or nearly identical questions.
10. Questions should be useful for college exam preparation.
11. Return ONLY valid JSON.
12. Do not use Markdown outside the JSON.

Lecture transcript:

{combined_transcript}
"""

        print(
            f"Generating {num_questions} quiz questions..."
        )

        try:

            response = (
                self.client.models.generate_content(
                    model=self.model_name,
                    contents=prompt
                )
            )

            response_text = response.text.strip()

            response_text = self._clean_json_response(
                response_text
            )

            result = json.loads(
                response_text
            )

            quiz = result.get(
                "quiz",
                []
            )

            return quiz

        except json.JSONDecodeError:

            print(
                "Warning: Gemini returned invalid JSON "
                "for the quiz."
            )

            print(
                response_text
            )

            return []

        except Exception as error:

            print(
                "Quiz generation error:",
                error
            )

            raise

    # ==================================================
# ASK AI ABOUT LECTURE
# ==================================================

    def ask_about_lecture(
        self,
        question,
        transcript
    ):
        """
        Answer a user's question using the
        uploaded lecture transcript.
        """

        if not question.strip():

            return (
                "Please enter a question."
            )

        if not transcript.strip():

            return (
                "No lecture transcript is available."
            )

        prompt = f"""
You are an AI lecture study assistant.

Answer the student's question using the
lecture transcript provided below.

Rules:

1. Give a clear and easy-to-understand answer.
2. Prefer information from the lecture.
3. Do not invent information.
4. If the answer is not present in the lecture,
   clearly say that it is not covered in the lecture.
5. Use examples when they are supported by the lecture.
6. Format the answer clearly for a college student.

Student Question:

{question}

Lecture Transcript:

{transcript}
"""

        response = (
            self.client.models.generate_content(
                model=self.model_name,
                contents=prompt
            )
        )

        return response.text.strip()

        

    # ==================================================
    # REMOVE DUPLICATE TOPICS
    # ==================================================

    def _remove_duplicate_topics(self, topics):
        """
        Remove duplicate topics while preserving
        the original order.
        """

        if not topics:
            return []

        unique_topics = []

        seen_topics = set()

        for topic in topics:

            main_topic = topic.get(
                "main_topic",
                ""
            ).strip()

            if not main_topic:
                continue

            topic_key = main_topic.lower()

            if topic_key in seen_topics:
                continue

            seen_topics.add(
                topic_key
            )

            unique_topics.append(
                topic
            )

        return unique_topics