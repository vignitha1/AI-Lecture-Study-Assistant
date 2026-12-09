import streamlit as st


def section_title(
    icon,
    title,
    description=None
):
    st.markdown(
        f"""
        <div class="section-title">
            {icon} {title}
        </div>
        """,
        unsafe_allow_html=True
    )

    if description:
        st.caption(description)


def info_card(
    icon,
    title,
    text
):
    st.markdown(
        f"""
        <div class="feature-card">

            <h3>
                {icon} {title}
            </h3>

            <p>
                {text}
            </p>

        </div>
        """,
        unsafe_allow_html=True
    )


def show_success_banner(
    message
):
    st.success(
        f"✅ {message}"
    )


def show_error_banner(
    message
):
    st.error(
        f"❌ {message}"
    )