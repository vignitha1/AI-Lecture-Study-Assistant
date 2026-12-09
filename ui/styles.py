
import streamlit as st


def load_custom_css():
    st.markdown(
        """
        <style>

        /* ================================
           GLOBAL
        ================================= */

        .stApp {
            background: linear-gradient(
                135deg,
                #f8fafc 0%,
                #eef2ff 50%,
                #f8fafc 100%
            );
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 3rem;
            max-width: 1200px;
        }

        /* ================================
           HERO SECTION
        ================================= */

        .hero {
            padding: 2.2rem;
            border-radius: 24px;
            background: linear-gradient(
                135deg,
                #312e81,
                #4f46e5,
                #6366f1
            );
            color: white;
            margin-bottom: 2rem;
            box-shadow: 0 12px 35px rgba(79, 70, 229, 0.20);
        }

        .hero-title {
            font-size: 2.6rem;
            font-weight: 800;
            margin-bottom: 0.7rem;
            color: #ffffff;
            line-height: 1.3;
        }

        .hero-subtitle {
            font-size: 1.05rem;
            line-height: 1.7;
            color: #e0e7ff;
            opacity: 0.95;
        }

        /* ================================
           SECTION HEADINGS
        ================================= */

        .section-title {
            font-size: 1.7rem;
            font-weight: 750;
            margin-top: 1.5rem;
            margin-bottom: 1rem;
            color: #1e1b4b;
        }

        /* ================================
           METRIC CARDS
        ================================= */

        .metric-card {
            background: white;
            padding: 1.2rem;
            border-radius: 18px;
            border: 1px solid #e2e8f0;
            box-shadow: 0 6px 20px rgba(15, 23, 42, 0.06);
            text-align: center;
            min-height: 120px;
        }

        .metric-icon {
            font-size: 1.7rem;
        }

        .metric-value {
            font-size: 1.6rem;
            font-weight: 800;
            color: #312e81;
        }

        .metric-label {
            color: #64748b;
            font-size: 0.9rem;
        }

        /* ================================
           GENERAL CARDS
        ================================= */

        .feature-card {
            background: white;
            padding: 1.4rem;
            border-radius: 18px;
            border: 1px solid #e2e8f0;
            box-shadow: 0 6px 20px rgba(15, 23, 42, 0.05);
            margin-bottom: 1rem;
        }

        /* ================================
           BUTTONS
        ================================= */

        .stButton > button {
            border-radius: 12px;
            font-weight: 650;
            min-height: 44px;
            transition: all 0.2s ease;
        }

        .stButton > button:hover {
            transform: translateY(-1px);
            box-shadow: 0 6px 18px rgba(79, 70, 229, 0.15);
        }

        /* ================================
           INPUTS
        ================================= */

        .stTextInput input,
        .stTextArea textarea {
            border-radius: 12px;
        }

        /* ================================
           FILE UPLOADER
        ================================= */

        [data-testid="stFileUploader"] {
            background: white;
            border-radius: 18px;
            padding: 0.7rem;
            border: 1px solid #e2e8f0;
        }

        /* ================================
           ALERTS
        ================================= */

        .stAlert {
            border-radius: 14px;
        }

        /* ================================
           EXPANDERS
        ================================= */

        .streamlit-expanderHeader {
            border-radius: 12px;
            font-weight: 650;
        }

        /* ================================
           SIDEBAR
        ================================= */

        [data-testid="stSidebar"] {
            background: #111827;
        }

        [data-testid="stSidebar"] * {
            color: #f8fafc;
        }

        /* ================================
           DIVIDERS
        ================================= */

        hr {
            margin-top: 2rem;
            margin-bottom: 2rem;
        }

        /* ================================
           MOBILE RESPONSIVENESS
        ================================= */

        @media (max-width: 768px) {

            .hero {
                padding: 1.5rem;
            }

            .hero-title {
                font-size: 2rem;
            }

            .hero-subtitle {
                font-size: 0.95rem;
            }

        }

        </style>
        """,
        unsafe_allow_html=True
    )


# ================================
# HERO SECTION
# ================================

def show_hero():
    st.markdown(
        """
        <div class="hero">

            <div class="hero-title">
                🎓 AI Lecture Study Assistant
            </div>

            <div class="hero-subtitle">
                Upload your lecture and transform it into
                transcripts, AI topics, study notes, and
                exam-oriented quizzes.
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )


# ================================
# METRIC CARD
# ================================

def show_metric_card(icon, value, label):
    st.markdown(
        f"""
        <div class="metric-card">

            <div class="metric-icon">
                {icon}
            </div>

            <div class="metric-value">
                {value}
            </div>

            <div class="metric-label">
                {label}
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )
