import time
from pathlib import Path

import streamlit as st


from utils.file_handler import (
    validate_file,
    save_uploaded_file,
    save_transcript,
    format_file_size,
    get_media_duration,
    format_duration,
)

from utils.text_utils import (
    clean_transcript,
    split_into_chunks,
    get_text_statistics,
)

from ui.styles import load_custom_css, show_hero
from modules.speech_to_text import SpeechToText
from modules.ai_processor import AIProcessor


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="AI Lecture Study Assistant",
    page_icon="🎓",
    layout="wide",
)

load_custom_css()
show_hero()

# ==================================================
# CUSTOM UI
# ==================================================

st.markdown(
    """
    <style>

    .main-title {
        text-align: center;
        font-size: 42px;
        font-weight: 700;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        font-size: 18px;
        margin-bottom: 25px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ==================================================
# LOAD WHISPER MODEL
# ==================================================

@st.cache_resource
def load_whisper_model():

    return SpeechToText(
        model_size="base",
        device="cpu",
        compute_type="int8",
    )


# ==================================================
# LOAD AI PROCESSOR
# ==================================================

@st.cache_resource
def load_ai_processor():

    return AIProcessor()


# ==================================================
# DISPLAY AI TOPICS
# ==================================================

def display_topics(topics):

    if not topics:

        st.warning(
            "⚠️ No topics could be extracted."
        )

        return

    st.subheader(
        "🧠 AI-Generated Topics"
    )

    st.success(
        f"✅ {len(topics)} main topic(s) identified."
    )

    for index, topic in enumerate(
        topics,
        start=1,
    ):

        main_topic = topic.get(
            "main_topic",
            "Unnamed Topic",
        )

        st.markdown(
            f"### 📌 {index}. {main_topic}"
        )

        subtopics = topic.get(
            "subtopics",
            [],
        )

        if subtopics:

            st.markdown(
                "**Subtopics**"
            )

            for subtopic in subtopics:

                st.markdown(
                    f"- {subtopic}"
                )

        important_concepts = topic.get(
            "important_concepts",
            [],
        )

        if important_concepts:

            st.markdown(
                "**Important Concepts**"
            )

            for concept in important_concepts:

                st.markdown(
                    f"- {concept}"
                )

        keywords = topic.get(
            "keywords",
            [],
        )

        if keywords:

            st.markdown(
                "**Keywords**"
            )

            st.write(
                ", ".join(keywords)
            )

        if index < len(topics):

            st.divider()


# ==================================================
# DISPLAY STUDY NOTES
# ==================================================

def display_study_notes(study_notes):

    if not study_notes:

        st.warning(
            "⚠️ No study notes were generated."
        )

        return

    notes = study_notes.get(
        "notes",
        [],
    )

    summary = study_notes.get(
        "summary",
        "",
    )

    key_takeaways = study_notes.get(
        "key_takeaways",
        [],
    )

    st.header(
        "📚 AI Study Notes"
    )

    # ------------------------------------------------
    # OVERALL SUMMARY
    # ------------------------------------------------

    if summary:

        st.subheader(
            "📝 Overall Summary"
        )

        st.info(
            summary
        )

    # ------------------------------------------------
    # TOPIC-WISE NOTES
    # ------------------------------------------------

    if notes:

        st.subheader(
            "📖 Topic-wise Notes"
        )

        for index, note in enumerate(
            notes,
            start=1,
        ):

            topic = note.get(
                "topic",
                f"Topic {index}",
            )

            st.markdown(
                f"### 📌 {index}. {topic}"
            )

            explanation = note.get(
                "explanation",
                "",
            )

            if explanation:

                st.markdown(
                    "**Explanation**"
                )

                st.write(
                    explanation
                )

            important_points = note.get(
                "important_points",
                [],
            )

            if important_points:

                st.markdown(
                    "**Important Points**"
                )

                for point in important_points:

                    st.markdown(
                        f"- {point}"
                    )

            definitions = note.get(
                "definitions",
                [],
            )

            if definitions:

                st.markdown(
                    "**Definitions**"
                )

                for definition in definitions:

                    if isinstance(
                        definition,
                        dict,
                    ):

                        term = definition.get(
                            "term",
                            "",
                        )

                        meaning = definition.get(
                            "meaning",
                            "",
                        )

                        st.markdown(
                            f"**{term}:** {meaning}"
                        )

                    else:

                        st.markdown(
                            f"- {definition}"
                        )

            examples = note.get(
                "examples",
                [],
            )

            if examples:

                st.markdown(
                    "**Examples**"
                )

                for example in examples:

                    st.markdown(
                        f"- {example}"
                    )

            if index < len(notes):

                st.divider()

    # ------------------------------------------------
    # KEY TAKEAWAYS
    # ------------------------------------------------

    if key_takeaways:

        st.subheader(
            "🎯 Key Takeaways"
        )

        for takeaway in key_takeaways:

            st.markdown(
                f"- {takeaway}"
            )


# ==================================================
# INTERACTIVE QUIZ
# ==================================================

def display_quiz(quiz):

    if not quiz:

        st.warning(
            "⚠️ No quiz questions were generated."
        )

        return

    st.header(
        "📝 AI Quiz"
    )

    st.write(
        "Select one answer for each question "
        "and submit the quiz to see your score."
    )

    # Initialize answers
    if "quiz_answers" not in st.session_state:

        st.session_state[
            "quiz_answers"
        ] = {}

    if "quiz_submitted" not in st.session_state:

        st.session_state[
            "quiz_submitted"
        ] = False

    # ----------------------------------------------
    # QUESTIONS
    # ----------------------------------------------

    for index, question in enumerate(
        quiz
    ):

        question_text = question.get(
            "question",
            f"Question {index + 1}"
        )

        options = question.get(
            "options",
            {}
        )

        st.markdown(
            f"### Q{index + 1}. {question_text}"
        )

        option_keys = [
            "A",
            "B",
            "C",
            "D"
        ]

        option_labels = []

        for key in option_keys:

            option_labels.append(
                f"{key}. {options.get(key, '')}"
            )

        selected = st.radio(
            "Choose your answer:",
            option_labels,
            key=f"quiz_question_{index}",
            index=None
        )

        if selected:

            selected_letter = selected[0]

            st.session_state[
                "quiz_answers"
            ][index] = selected_letter

        # ------------------------------------------
        # SHOW RESULT AFTER SUBMISSION
        # ------------------------------------------

        if st.session_state[
            "quiz_submitted"
        ]:

            correct_answer = question.get(
                "correct_answer",
                ""
            )

            explanation = question.get(
                "explanation",
                ""
            )

            user_answer = (
                st.session_state[
                    "quiz_answers"
                ].get(index)
            )

            if user_answer == correct_answer:

                st.success(
                    f"✅ Correct! Answer: "
                    f"{correct_answer}"
                )

            else:

                st.error(
                    f"❌ Incorrect. "
                    f"Correct answer: "
                    f"{correct_answer}"
                )

            if explanation:

                st.info(
                    f"💡 {explanation}"
                )

        if index < len(quiz) - 1:

            st.divider()

    # ----------------------------------------------
    # SUBMIT
    # ----------------------------------------------

    if not st.session_state[
        "quiz_submitted"
    ]:

        if st.button(
            "🎯 Submit Quiz",
            type="primary",
            use_container_width=True
        ):

            unanswered = []

            for index in range(
                len(quiz)
            ):

                if index not in (
                    st.session_state[
                        "quiz_answers"
                    ]
                ):

                    unanswered.append(
                        index + 1
                    )

            if unanswered:

                st.warning(
                    "⚠️ Please answer question(s): "
                    + ", ".join(
                        map(
                            str,
                            unanswered
                        )
                    )
                )

            else:

                st.session_state[
                    "quiz_submitted"
                ] = True

                st.rerun()

    # ----------------------------------------------
    # SCORE
    # ----------------------------------------------

    if st.session_state[
        "quiz_submitted"
    ]:

        score = 0

        for index, question in enumerate(
            quiz
        ):

            correct_answer = question.get(
                "correct_answer",
                ""
            )

            user_answer = (
                st.session_state[
                    "quiz_answers"
                ].get(index)
            )

            if user_answer == correct_answer:

                score += 1

        total = len(quiz)

        percentage = (
            score / total * 100
            if total > 0
            else 0
        )

        st.divider()

        st.subheader(
            "📊 Quiz Result"
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Score",
                f"{score}/{total}"
            )

        with col2:

            st.metric(
                "Percentage",
                f"{percentage:.0f}%"
            )

        with col3:

            if percentage >= 80:

                performance = "Excellent 🎉"

            elif percentage >= 60:

                performance = "Good 👍"

            elif percentage >= 40:

                performance = "Needs Improvement 📖"

            else:

                performance = "Keep Studying 💪"

            st.metric(
                "Performance",
                performance
            )

        if st.button(
            "🔄 Retake Quiz",
            use_container_width=True
        ):

            st.session_state[
                "quiz_answers"
            ] = {}

            st.session_state[
                "quiz_submitted"
            ] = False

            st.rerun()



# ==================================================
# MAIN APPLICATION
# ==================================================

def main():

    st.markdown(
       """
       <div class="main-title">
           🎓 AI Lecture Study Assistant
       </div>
       """,
       unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="subtitle">
            Transform lectures into transcripts,
            AI-powered study notes, quizzes,
            and interactive learning.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write(
        "Upload your lecture and transform it "
        "into transcripts, AI topics, study notes, "
        "and exam-oriented quizzes."
    )

    st.divider()

    # ==================================================
    # UPLOAD LECTURE
    # ==================================================

    st.header(
        "📤 Upload Lecture"
    )

    uploaded_file = st.file_uploader(
        "Choose a lecture file",
        type=[
            "mp3",
            "wav",
            "m4a",
            "mp4",
        ],
        help=(
            "Supported formats: MP3, WAV, "
            "M4A and MP4."
        ),
    )

    if uploaded_file is None:

        st.info(
            "Please upload a lecture file to continue."
        )

        return

    # ==================================================
    # VALIDATE FILE
    # ==================================================

    is_valid, error_message = validate_file(
        uploaded_file
    )

    if not is_valid:

        st.error(
            f"❌ {error_message}"
        )

        return

    st.success(
        "✅ Lecture file is valid."
    )

    # ==================================================
    # SAVE UPLOADED FILE
    # ==================================================

    if (
        "uploaded_filename" not in st.session_state
        or st.session_state["uploaded_filename"]
        != uploaded_file.name
    ):

        try:

            saved_file_path = save_uploaded_file(
                uploaded_file
            )

            st.session_state[
                "saved_file_path"
            ] = saved_file_path

            st.session_state[
                "uploaded_filename"
            ] = uploaded_file.name

            # ------------------------------------------
            # CLEAR OLD DATA
            # ------------------------------------------

            st.session_state.pop(
                "transcript",
                None,
            )

            st.session_state.pop(
                "transcript_path",
                None,
            )

            st.session_state.pop(
                "segments",
                None,
            )

            st.session_state.pop(
                "processing_time",
                None,
            )

            st.session_state.pop(
                "cleaned_transcript",
                None,
            )

            st.session_state.pop(
                "transcript_chunks",
                None,
            )

            st.session_state.pop(
                "text_statistics",
                None,
            )

            st.session_state.pop(
                "topics",
                None,
            )

            st.session_state.pop(
                "study_notes",
                None,
            )

            st.session_state.pop(
                "quiz",
                None,
            )

        except Exception as error:

            st.error(
                "❌ Could not save the lecture file."
            )

            st.exception(error)

            st.stop()

    saved_file_path = st.session_state[
        "saved_file_path"
    ]

    # ==================================================
    # FILE INFORMATION
    # ==================================================

    st.subheader(
        "📄 File Information"
    )

    file_size = format_file_size(
        uploaded_file.size
    )

    duration = get_media_duration(
        saved_file_path
    )

    duration_text = format_duration(
        duration
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "File Name",
            uploaded_file.name,
        )

    with col2:

        st.metric(
            "File Type",
            uploaded_file.type,
        )

    with col3:

        st.metric(
            "File Size",
            file_size,
        )

    with col4:

        st.metric(
            "Duration",
            duration_text,
        )

    # ==================================================
    # SPEECH TO TEXT
    # ==================================================

    st.divider()

    st.header(
        "🎙️ Speech-to-Text"
    )

    st.info(
        "For testing, use a short 1–5 minute lecture clip."
    )

    if st.button(
        "🎙️ Transcribe Lecture",
        type="primary",
        use_container_width=True,
    ):

        try:

            start_time = time.time()

            # ------------------------------------------
            # LOAD WHISPER
            # ------------------------------------------

            with st.status(
                "Preparing Whisper...",
                expanded=True,
            ) as status:

                st.write(
                    "Loading speech recognition model..."
                )

                speech_to_text = (
                    load_whisper_model()
                )

                st.write(
                    "Whisper model is ready."
                )

                status.update(
                    label="Whisper ready",
                    state="complete",
                )

            # ------------------------------------------
            # TRANSCRIBE
            # ------------------------------------------

            with st.status(
                "Transcribing lecture...",
                expanded=True,
            ) as status:

                st.write(
                    "🎙️ Whisper is processing your lecture."
                )

                st.write(
                    "Please keep this page open "
                    "until transcription finishes."
                )

                transcript, segments = (
                    speech_to_text.transcribe(
                        saved_file_path
                    )
                )

                if not transcript.strip():

                    status.update(
                        label="No speech detected",
                        state="error",
                    )

                    st.warning(
                        "⚠️ No speech could be detected."
                    )

                    st.stop()

                # --------------------------------------
                # CLEAN TRANSCRIPT
                # --------------------------------------

                cleaned_transcript = (
                    clean_transcript(
                        transcript
                    )
                )

                # --------------------------------------
                # SPLIT INTO CHUNKS
                # --------------------------------------

                transcript_chunks = (
                    split_into_chunks(
                        cleaned_transcript,
                        max_words=700,
                        overlap_words=100,
                    )
                )

                # --------------------------------------
                # TEXT STATISTICS
                # --------------------------------------

                text_statistics = (
                    get_text_statistics(
                        cleaned_transcript
                    )
                )

                # --------------------------------------
                # SAVE TRANSCRIPT
                # --------------------------------------

                transcript_path = save_transcript(
                    cleaned_transcript,
                    uploaded_file.name,
                )

                processing_time = (
                    time.time() - start_time
                )

                # --------------------------------------
                # SAVE SESSION DATA
                # --------------------------------------

                st.session_state[
                    "transcript"
                ] = transcript

                st.session_state[
                    "cleaned_transcript"
                ] = cleaned_transcript

                st.session_state[
                    "transcript_chunks"
                ] = transcript_chunks

                st.session_state[
                    "text_statistics"
                ] = text_statistics

                st.session_state[
                    "segments"
                ] = segments

                st.session_state[
                    "transcript_path"
                ] = transcript_path

                st.session_state[
                    "processing_time"
                ] = processing_time

                # --------------------------------------
                # CLEAR OLD AI RESULTS
                # --------------------------------------

                st.session_state.pop(
                    "topics",
                    None,
                )

                st.session_state.pop(
                    "study_notes",
                    None,
                )

                st.session_state.pop(
                    "quiz",
                    None,
                )

                st.session_state.pop(
                    "quiz_answers",
                    None
                )

                st.session_state.pop(
                    "quiz_submitted",
                    None
                )

                st.session_state.pop(
                    "last_ai_question",
                    None
               )

                st.session_state.pop(
                    "last_ai_answer",
                    None
                )

                status.update(
                    label="Transcription completed",
                    state="complete",
                )

            st.success(
                "✅ Lecture transcription completed!"
            )

            st.success(
                "📄 Transcript automatically saved."
            )

        except Exception as error:

            st.error(
                "❌ Transcription failed."
            )

            st.exception(error)

            print(
                "TRANSCRIPTION ERROR:",
                error,
            )

    # ==================================================
    # STOP IF NO TRANSCRIPT
    # ==================================================

    if "transcript" not in st.session_state:

        return

    # ==================================================
    # TRANSCRIPT
    # ==================================================

    st.divider()

    st.header(
        "📝 Lecture Transcript"
    )

    cleaned_transcript = (
        st.session_state.get(
            "cleaned_transcript",
            st.session_state["transcript"],
        )
    )

    # ==================================================
    # TEXT STATISTICS
    # ==================================================

    if "text_statistics" in st.session_state:

        stats = st.session_state[
            "text_statistics"
        ]

        stat1, stat2, stat3 = st.columns(3)

        with stat1:

            st.metric(
                "Characters",
                stats["characters"],
            )

        with stat2:

            st.metric(
                "Words",
                stats["words"],
            )

        with stat3:

            st.metric(
                "Lines",
                stats["lines"],
            )

    # ==================================================
    # PROCESSING TIME
    # ==================================================

    if "processing_time" in st.session_state:

        processing_time = (
            st.session_state[
                "processing_time"
            ]
        )

        st.caption(
            f"⏱️ Processing time: "
            f"{processing_time:.2f} seconds"
        )

    # ==================================================
    # CLEANED TRANSCRIPT
    # ==================================================

    with st.expander(
        "📄 View Cleaned Transcript",
        expanded=True,
    ):

        st.text_area(
            "Cleaned Transcript",
            value=cleaned_transcript,
            height=400,
            label_visibility="collapsed",
        )

    # ==================================================
    # TRANSCRIPT CHUNKS
    # ==================================================

    st.subheader(
        "🧩 Transcript Processing"
    )

    transcript_chunks = (
        st.session_state.get(
            "transcript_chunks",
            [],
        )
    )

    st.write(
        f"Transcript divided into "
        f"**{len(transcript_chunks)} "
        f"processing chunk(s)**."
    )

    with st.expander(
        "View Processing Chunks"
    ):

        for index, chunk in enumerate(
            transcript_chunks,
            start=1,
        ):

            st.markdown(
                f"### Chunk {index}"
            )

            st.write(
                chunk
            )

    # ==================================================
    # AI TOPIC EXTRACTION
    # ==================================================

    st.divider()

    st.header(
        "🧠 AI Topic Extraction"
    )

    st.write(
        "Gemini will analyze the processed "
        "lecture transcript and identify the "
        "important academic topics."
    )

    if st.button(
        "🧠 Extract AI Topics",
        type="primary",
        use_container_width=True,
    ):

        if not transcript_chunks:

            st.warning(
                "⚠️ No transcript chunks are available."
            )

        else:

            try:

                with st.status(
                    "Analyzing lecture with Gemini...",
                    expanded=True,
                ) as status:

                    st.write(
                        "Connecting to Gemini..."
                    )

                    ai_processor = (
                        load_ai_processor()
                    )

                    st.write(
                        f"Processing "
                        f"{len(transcript_chunks)} "
                        f"transcript chunk(s)..."
                    )

                    # ----------------------------------
                    # TEMPORARY DEBUG INFORMATION
                    # ----------------------------------

                    print(
                        "\n========== TOPIC DEBUG =========="
                    )

                    print(
                        "Number of chunks:",
                        len(transcript_chunks),
                    )

                    for i, chunk in enumerate(
                        transcript_chunks,
                        start=1,
                    ):

                        print(
                            f"\n--- Chunk {i} ---"
                        )

                        print(
                            chunk[:2000]
                        )

                    print(
                        "\n=================================\n"
                    )

                    topics = (
                        ai_processor.extract_topics(
                            transcript_chunks
                        )
                    )

                    # ----------------------------------
                    # HANDLE EMPTY RESULT
                    # ----------------------------------

                    if topics is None:

                        topics = []

                    st.session_state[
                        "topics"
                    ] = topics

                    status.update(
                        label="AI topic extraction completed",
                        state="complete",
                    )

                if topics:

                    st.success(
                        "✅ AI topics extracted successfully!"
                    )

                else:

                    st.warning(
                        "⚠️ Gemini did not return any topics."
                    )

            except Exception as error:

                st.error(
                    "❌ AI topic extraction failed."
                )

                st.exception(error)

                print(
                    "\n================ TOPIC ERROR ================\n"
                )

                import traceback

                traceback.print_exc()

                print(
                    "\n=============================================\n"
                )

    # ==================================================
    # DISPLAY TOPICS
    # ==================================================

    if "topics" in st.session_state:

        st.divider()

        display_topics(
            st.session_state[
                "topics"
            ]
        )

    # ==================================================
    # AI STUDY NOTES
    # ==================================================

    st.divider()

    st.header(
        "📚 AI Study Notes"
    )

    st.write(
        "Generate exam-friendly study notes "
        "from your lecture transcript."
    )

    if st.button(
        "📚 Generate Study Notes",
        type="primary",
        use_container_width=True,
    ):

        if not transcript_chunks:

            st.warning(
                "⚠️ No transcript chunks are available."
            )

        else:

            try:

                with st.status(
                    "Generating study notes with Gemini...",
                    expanded=True,
                ) as status:

                    st.write(
                        "Connecting to Gemini..."
                    )

                    ai_processor = (
                        load_ai_processor()
                    )

                    st.write(
                        f"Generating notes from "
                        f"{len(transcript_chunks)} "
                        f"transcript chunk(s)..."
                    )

                    study_notes = (
                        ai_processor.generate_study_notes(
                            transcript_chunks
                        )
                    )

                    st.session_state[
                        "study_notes"
                    ] = study_notes

                    status.update(
                        label="Study notes generated",
                        state="complete",
                    )

                if study_notes:

                    st.success(
                        "✅ Study notes generated successfully!"
                    )

                else:

                    st.warning(
                        "⚠️ No study notes were generated."
                    )

            except Exception as error:

                st.error(
                    "❌ Study note generation failed."
                )

                st.exception(error)

                print(
                    "\n================ STUDY NOTES ERROR ================\n"
                )

                import traceback

                traceback.print_exc()

                print(
                    "\n====================================================\n"
                )

    # ==================================================
    # DISPLAY STUDY NOTES
    # ==================================================

    if "study_notes" in st.session_state:

        st.divider()

        display_study_notes(
            st.session_state[
                "study_notes"
            ]
        )

    # ==================================================
    # AI QUIZ GENERATOR
    # ==================================================

    st.divider()

    st.header(
        "📝 AI Quiz Generator"
    )

    st.write(
        "Generate exam-oriented multiple-choice "
        "questions from your lecture."
    )

    if st.button(
        "📝 Generate Quiz",
        type="primary",
        use_container_width=True,
    ):

        if not transcript_chunks:

            st.warning(
                "⚠️ No transcript chunks are available."
            )

        else:

            try:

                with st.status(
                    "Generating quiz with Gemini...",
                    expanded=True,
                ) as status:

                    st.write(
                        "Connecting to Gemini..."
                    )

                    ai_processor = (
                        load_ai_processor()
                    )

                    st.write(
                        "Creating 5 exam-style questions..."
                    )

                    quiz = (
                        ai_processor.generate_quiz(
                            transcript_chunks,
                            num_questions=5,
                        )
                    )

                    st.session_state[
                        "quiz"
                    ] = quiz

                    st.session_state[
                        "quiz_answers"
                    ] = {}

                    st.session_state[
                        "quiz_submitted"
                    ] = False

                    status.update(
                        label="Quiz generated",
                        state="complete",
                    )

                if quiz:

                    st.success(
                        "✅ Quiz generated successfully!"
                    )

                else:

                    st.warning(
                        "⚠️ No quiz questions were generated."
                    )

            except Exception as error:

                st.error(
                    "❌ Quiz generation failed."
                )

                st.exception(error)

                print(
                    "\n================ QUIZ ERROR ================\n"
                )

                import traceback

                traceback.print_exc()

                print(
                    "\n============================================\n"
                )

    # ==================================================
    # DISPLAY QUIZ
    # ==================================================

    if "quiz" in st.session_state:

        st.divider()

        display_quiz(
            st.session_state[
                "quiz"
            ]
        )

    if (
        "quiz_submitted"
        in st.session_state
        and st.session_state[
            "quiz_submitted"
        ]
    ):

        quiz_data = st.session_state.get(
            "quiz",
            []
        )

        quiz_answers = st.session_state.get(
            "quiz_answers",
            {}
        )

        dashboard_score = 0

        for index, question in enumerate(
            quiz_data
        ):

            if (
                 quiz_answers.get(index)
                 == question.get(
                     "correct_answer",
                     ""
                 )
            ):

                 dashboard_score += 1

        dashboard_total = len(
            quiz_data
        )

        dashboard_percentage = (
            dashboard_score
            / dashboard_total
            * 100
            if dashboard_total
            else 0
        )

        st.metric(
            "🎯 Quiz Score",
            f"{dashboard_score}/{dashboard_total} "
            f"({dashboard_percentage:.0f}%)"
        )    


    # ==================================================
# ASK AI ABOUT LECTURE
# ==================================================

    st.divider()

    st.header(
        "🤖 Ask AI About Your Lecture"
    )

    st.write(
        "Ask questions about the uploaded lecture "
        "and get explanations based on its transcript."
    )

    question = st.text_input(
        "💬 Enter your question",
        placeholder=(
            "Example: Explain Java tokens in simple words."
        )
    )

    if st.button(
        "🤖 Ask AI",
        use_container_width=True
    ):

        if not question.strip():

            st.warning(
                "⚠️ Please enter a question."
            )

        else:

            try:

                with st.spinner(
                    "🤖 AI is thinking..."
                ):

                    ai_processor = (
                        load_ai_processor()
                    )

                    answer = (
                        ai_processor.ask_about_lecture(
                            question,
                            cleaned_transcript
                        )
                    )

                st.session_state[
                    "last_ai_question"
                ] = question

                st.session_state[
                    "last_ai_answer"
                ] = answer

            except Exception as error:

                st.error(
                    "❌ Could not get an AI answer."
                )

                st.exception(error)


    if (
        "last_ai_answer"
        in st.session_state
    ):

         st.subheader(
             "💡 AI Answer"
         )

         st.markdown(
             st.session_state[
                 "last_ai_answer"
             ]
         )    

    # ==================================================
    # DOWNLOAD TRANSCRIPT
    # ==================================================

    st.divider()

    st.subheader(
        "📥 Download"
    )

    transcript_path = st.session_state[
        "transcript_path"
    ]

    transcript_file = Path(
        transcript_path
    )

    if transcript_file.exists():

        with open(
            transcript_file,
            "rb",
        ) as file:

            transcript_bytes = file.read()

        st.download_button(
            label="⬇️ Download Transcript (.txt)",
            data=transcript_bytes,
            file_name=transcript_file.name,
            mime="text/plain",
            use_container_width=True,
        )

        st.caption(
            f"Saved file: {transcript_path}"
        )

    else:

        st.warning(
            "⚠️ Transcript file could not be found."
        )

    # ==================================================
# STUDY DASHBOARD
# ==================================================

    st.divider()

    st.header(
        "📊 Study Dashboard"
    )

    topics_count = len(
        st.session_state.get(
            "topics",
            []
        )
    )

    quiz_count = len(
        st.session_state.get(
            "quiz",
            []
        )
    )

    study_notes_available = (
        "study_notes"
        in st.session_state
    )

    transcript_word_count = (
        st.session_state
        .get(
            "text_statistics",
            {}
        )
        .get(
            "words",
            0
        )
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "📝 Words",
            transcript_word_count
        )

    with col2:

        st.metric(
            "🧠 Topics",
            topics_count
        )

    with col3:

        st.metric(
            "📝 Quiz Questions",
            quiz_count
        )

    with col4:

        notes_status = (
            "✅ Ready"
            if study_notes_available
            else "⏳ Not Generated"
        )

        st.metric(
            "📚 Study Notes",
            notes_status
        )

    # ==================================================
# DOWNLOAD STUDY MATERIALS
# ==================================================

    st.divider()

    st.header(
        "📥 Download Study Materials"
    )

# ----------------------------------------------
# TRANSCRIPT
# ----------------------------------------------

    st.subheader(
        "📝 Transcript"
    )

    st.download_button(
        label="⬇️ Download Transcript",
        data=cleaned_transcript,
        file_name="lecture_transcript.txt",
        mime="text/plain",
        use_container_width=True
   )


# ----------------------------------------------
# STUDY NOTES
# ----------------------------------------------

if "study_notes" in st.session_state:

    study_notes_text = ""

    study_notes = st.session_state[
        "study_notes"
       ]

    summary = study_notes.get(
           "summary",
           ""
       )

    if summary:

        study_notes_text += (
               "OVERALL SUMMARY\n"
               "================\n\n"
           )

        study_notes_text += (
            summary
               + "\n\n"
           )

    notes = study_notes.get(
           "notes",
           []
       )

    for index, note in enumerate(
           notes,
           start=1
       ):

        study_notes_text += (
               f"TOPIC {index}: "
               f"{note.get('topic', '')}\n"
            )

        study_notes_text += (
               "-" * 50
               + "\n"
            )

        explanation = note.get(
               "explanation",
               ""
            )

        if explanation:

            study_notes_text += (
                   "\nExplanation:\n"
                   + explanation
                   + "\n"
               )

        important_points = note.get(
              "important_points",
               []
            )

        if important_points:

            study_notes_text += (
                  "\nImportant Points:\n"
              )

            for point in important_points:

                study_notes_text += (
                      f"- {point}\n"
                  )

        definitions = note.get(
               "definitions",
               []
            )

        if definitions:

            study_notes_text += (
                "\nDefinitions:\n"
            )

            for definition in definitions:

                study_notes_text += (
                    f"- "
                    f"{definition.get('term', '')}: "
                    f"{definition.get('meaning', '')}\n"
                )

        examples = note.get(
            "examples",
            []
        )

        if examples:

            study_notes_text += (
                "\nExamples:\n"
            )

            for example in examples:

                study_notes_text += (
                    f"- {example}\n"
                )

        study_notes_text += "\n\n"

    key_takeaways = study_notes.get(
        "key_takeaways",
        []
    )

    if key_takeaways:

        study_notes_text += (
            "KEY TAKEAWAYS\n"
            "==============\n"
        )

        for takeaway in key_takeaways:

            study_notes_text += (
                f"- {takeaway}\n"
            )

    st.download_button(
        label="⬇️ Download Study Notes",
        data=study_notes_text,
        file_name="ai_study_notes.txt",
        mime="text/plain",
        use_container_width=True
    )


# ----------------------------------------------
# QUIZ
# ----------------------------------------------

if "quiz" in st.session_state:

    quiz_text = ""

    quiz_data = st.session_state[
        "quiz"
    ]

    quiz_text += (
        "AI GENERATED QUIZ\n"
        "=================\n\n"
    )

    for index, question in enumerate(
        quiz_data,
        start=1
    ):

        quiz_text += (
            f"Q{index}. "
            f"{question.get('question', '')}\n\n"
        )

        options = question.get(
            "options",
            {}
        )

        for key in [
            "A",
            "B",
            "C",
            "D"
        ]:

            quiz_text += (
                f"{key}. "
                f"{options.get(key, '')}\n"
            )

        quiz_text += (
            "\nCorrect Answer: "
            + question.get(
                "correct_answer",
                ""
            )
            + "\n"
        )

        quiz_text += (
            "Explanation: "
            + question.get(
                "explanation",
                ""
            )
            + "\n"
        )

        quiz_text += (
            "Difficulty: "
            + question.get(
                "difficulty",
                ""
            )
            + "\n\n"
        )

    st.download_button(
        label="⬇️ Download Quiz",
        data=quiz_text,
        file_name="ai_quiz.txt",
        mime="text/plain",
        use_container_width=True
    )    

# ==================================================
# RUN APPLICATION
# ==================================================

if __name__ == "__main__":

    main()