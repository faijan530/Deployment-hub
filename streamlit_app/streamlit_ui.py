"""Streamlit interface for FaizAI."""

from pathlib import Path
import sys
from typing import get_args
from uuid import uuid4

import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.chatbot import generate_response
from app.feedback_logger import save_feedback
from app.guardrails import UserInput, validate_user_data


st.set_page_config(
    page_title="FaizAI | Intelligent AI Workspace",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="auto",
)

st.markdown(
    """
    <style>
    :root {
        --ink: #f5edf7;
        --muted: #c0b4c8;
        --placeholder: #a99cb4;
        --page: #19141f;
        --sidebar: #131019;
        --panel: #231c2b;
        --input: #2b2335;
        --line: #49394f;
        --accent: #ec4899;
        --success: #4ade80;
        --warning: #fbbf24;
        --error: #fb7185;
    }

    .stApp {
        background:
            radial-gradient(ellipse at 82% 0%, rgba(236, 72, 153, 0.12), transparent 34rem),
            linear-gradient(145deg, var(--page) 0%, #1d1725 58%, #17121d 100%);
        color: var(--ink);
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stSidebar"] {
        background: var(--sidebar);
        border-right: 1px solid var(--line);
        color: var(--ink);
    }

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1.6rem;
    }

    [data-testid="stSidebar"] [data-testid="stWidgetLabel"],
    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
        color: var(--muted);
    }

    .block-container {
        max-width: 940px;
        padding-top: 2.4rem;
        padding-bottom: 7rem;
    }

    .brand-mark {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        margin-bottom: 1.8rem;
    }

    .brand-icon {
        display: grid;
        place-items: center;
        width: 2.6rem;
        height: 2.6rem;
        border: 1px solid rgba(236, 72, 153, 0.55);
        border-radius: 0.9rem;
        background: linear-gradient(145deg, rgba(236, 72, 153, 0.2), rgba(236, 72, 153, 0.06));
        color: var(--accent);
        font-size: 1.15rem;
    }

    .brand-icon svg {
        width: 1.75rem;
        height: 1.75rem;
    }

    .brand-name {
        color: var(--ink);
        font-size: 0.96rem;
        font-weight: 700;
        letter-spacing: 0.01em;
    }

    .brand-caption, .eyebrow {
        color: var(--muted);
        font-size: 0.76rem;
        letter-spacing: 0.11em;
        text-transform: uppercase;
    }

    .hero {
        padding: 1.7rem 0 1.5rem;
        border-bottom: 1px solid var(--line);
        margin-bottom: 1.6rem;
    }

    .hero h1 {
        margin: 0.45rem 0 0.55rem;
        color: var(--ink);
        font-size: clamp(2rem, 5vw, 3.2rem);
        font-weight: 720;
        letter-spacing: -0.055em;
        line-height: 1.08;
    }

    .hero-heading {
        display: flex;
        align-items: center;
        gap: 0.8rem;
    }

    .hero-heading h1 {
        margin: 0;
    }

    .hero-logo {
        flex: 0 0 auto;
        width: 2.7rem;
        height: 2.7rem;
        padding: 0.35rem;
        border: 1px solid rgba(236, 72, 153, 0.55);
        border-radius: 0.85rem;
        background: var(--panel);
    }

    .hero-copy {
        max-width: 42rem;
        color: var(--muted);
        font-size: 1rem;
        line-height: 1.65;
    }

    .hero-tagline {
        margin: 0.45rem 0 0.55rem;
        color: #ff83bc;
        font-size: 1rem;
        font-weight: 650;
    }

    .faizai-footer {
        padding: 1.2rem 0 0.4rem;
        border-top: 1px solid var(--line);
        margin-top: 2rem;
        color: var(--muted);
        font-size: 0.85rem;
        text-align: center;
    }

    .status-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.48rem 0.78rem;
        border: 1px solid var(--line);
        border-radius: 999px;
        background: var(--panel);
        color: var(--ink);
        font-size: 0.82rem;
        white-space: nowrap;
    }

    .status-dot {
        width: 0.48rem;
        height: 0.48rem;
        border-radius: 50%;
        background: var(--warning);
        box-shadow: 0 0 0.7rem rgba(251, 191, 36, 0.45);
    }

    .status-ready .status-dot {
        background: var(--success);
        box-shadow: 0 0 0.7rem rgba(74, 222, 128, 0.45);
    }

    [data-testid="stChatMessage"] {
        padding: 1rem 1.1rem;
        border: 1px solid var(--line);
        border-radius: 1.1rem;
        background: var(--panel);
        margin-bottom: 0.9rem;
    }

    [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] {
        color: var(--ink);
        line-height: 1.72;
    }

    [data-testid="stMarkdownContainer"] a {
        color: #ff83bc;
        text-decoration: underline;
        text-underline-offset: 0.16em;
    }

    [data-testid="stMarkdownContainer"] code:not(pre code) {
        border: 1px solid var(--line);
        border-radius: 0.3rem;
        background: #17121d;
        color: #ffb4d7;
    }

    [data-testid="stMarkdownContainer"] pre,
    [data-testid="stMarkdownContainer"] pre code {
        border: 1px solid var(--line);
        border-radius: 0.65rem;
        background: #17121d;
        color: var(--ink);
    }

    [data-testid="stMarkdownContainer"] table {
        border-color: var(--line);
    }

    [data-testid="stMarkdownContainer"] th {
        background: #30243a;
        color: var(--ink);
    }

    [data-testid="stMarkdownContainer"] td {
        border-color: var(--line);
        color: var(--ink);
    }

    div[data-testid="stForm"] {
        padding: 1rem;
        border: 1px solid var(--line);
        border-radius: 1rem;
        background: var(--panel);
    }

    [data-testid="stTextInput"] input,
    [data-testid="stNumberInput"] input,
    [data-testid="stTextArea"] textarea,
    [data-testid="stChatInput"] textarea {
        border-color: var(--line);
        background-color: var(--input);
        color: var(--ink);
        caret-color: var(--accent);
        -webkit-text-fill-color: var(--ink);
    }

    [data-testid="stTextInput"] [data-baseweb="input"],
    [data-testid="stNumberInput"] [data-baseweb="input"],
    [data-testid="stTextArea"] [data-baseweb="textarea"] {
        border: 1px solid var(--line);
        border-radius: 0.55rem;
        background: var(--input);
        transition: border-color 120ms ease, box-shadow 120ms ease;
    }

    [data-testid="stTextInput"] [data-baseweb="input"]:hover,
    [data-testid="stNumberInput"] [data-baseweb="input"]:hover,
    [data-testid="stTextArea"] [data-baseweb="textarea"]:hover {
        border-color: #9c6a93;
    }

    [data-testid="stTextInput"] input::placeholder,
    [data-testid="stNumberInput"] input::placeholder,
    [data-testid="stTextArea"] textarea::placeholder,
    [data-testid="stChatInput"] textarea::placeholder {
        color: var(--placeholder);
        -webkit-text-fill-color: var(--placeholder);
        opacity: 1;
    }

    [data-testid="stTextInput"] input:focus,
    [data-testid="stNumberInput"] input:focus,
    [data-testid="stTextArea"] textarea:focus,
    [data-testid="stChatInput"] textarea:focus {
        border-color: var(--accent);
        box-shadow: 0 0 0 1px var(--accent);
        outline: none;
    }

    [data-testid="stTextInput"] [data-baseweb="input"]:focus-within,
    [data-testid="stNumberInput"] [data-baseweb="input"]:focus-within,
    [data-testid="stTextArea"] [data-baseweb="textarea"]:focus-within {
        border-color: var(--accent);
        box-shadow: 0 0 0 1px var(--accent);
    }

    [data-testid="stTextInput"] input::selection,
    [data-testid="stNumberInput"] input::selection,
    [data-testid="stTextArea"] textarea::selection,
    [data-testid="stChatInput"] textarea::selection {
        background: rgba(236, 72, 153, 0.45);
        color: var(--ink);
    }

    [data-testid="stTextInput"] input:-webkit-autofill,
    [data-testid="stNumberInput"] input:-webkit-autofill {
        -webkit-text-fill-color: var(--ink);
        box-shadow: 0 0 0 1000px var(--input) inset;
        caret-color: var(--accent);
    }

    [data-testid="stNumberInput"] button {
        border-color: var(--line);
        background: var(--input);
        color: var(--ink);
    }

    [data-testid="stNumberInput"] button:hover,
    [data-testid="stNumberInput"] button:focus-visible {
        border-color: var(--accent);
        color: var(--ink);
    }

    [data-baseweb="select"] > div {
        border-color: var(--line);
        background: var(--input);
        color: var(--ink);
    }

    [data-baseweb="select"] svg {
        color: var(--muted);
        fill: currentColor;
    }

    [data-baseweb="popover"],
    [role="listbox"] {
        border: 1px solid var(--line);
        background: var(--panel);
        color: var(--ink);
    }

    [role="option"] {
        background: var(--panel);
        color: var(--ink);
    }

    [role="option"]:hover,
    [role="option"][aria-selected="true"] {
        background: #3a2a43;
        color: var(--ink);
    }

    [data-testid="stWidgetLabel"],
    [data-testid="stWidgetLabel"] p {
        color: var(--ink);
    }

    [data-testid="stWidgetLabel"] [aria-hidden="true"] {
        color: #ff83bc;
    }

    [data-testid="stTooltipHoverTarget"],
    [data-testid="stTooltipHoverTarget"] svg {
        color: var(--muted);
        fill: currentColor;
    }

    [role="tooltip"],
    [data-baseweb="tooltip"] {
        border: 1px solid var(--line);
        background: var(--panel);
        color: var(--ink);
    }

    [data-testid="stChatInputSubmitButton"]:not(:disabled) {
        border: 1px solid var(--line);
        background-color: var(--accent) !important;
        color: #24131d;
    }

    .stApp [data-testid="stChatInputSubmitButton"]:disabled {
        border-color: var(--line);
        background-color: #453b49 !important;
        color: var(--ink);
    }

    [data-testid="stChatInputSubmitButton"] svg {
        fill: currentColor;
    }

    div[data-testid="stButton"] > button[kind="primary"],
    div[data-testid="stFormSubmitButton"] > button[kind="primary"] {
        border: 1px solid var(--accent);
        border-radius: 0.75rem;
        background: var(--accent);
        color: #24131d;
        font-weight: 700;
    }

    div[data-testid="stButton"] > button[kind="primary"]:hover,
    div[data-testid="stFormSubmitButton"] > button[kind="primary"]:hover {
        border-color: #ff83bc;
        background: #ff83bc;
        color: #24131d;
    }

    [data-testid="stAlertContainer"] {
        border: 1px solid currentColor;
        border-radius: 0.85rem;
    }

    [data-testid="stAlertContainer"] [data-testid="stMarkdownContainer"],
    [data-testid="stAlertContainer"] [data-testid="stMarkdownContainer"] p {
        color: inherit;
    }

    .empty-state {
        padding: 1.7rem;
        border: 1px dashed var(--line);
        border-radius: 1.1rem;
        background: var(--panel);
        color: var(--muted);
        text-align: center;
    }

    .empty-icon {
        margin-bottom: 0.6rem;
        color: var(--accent);
        font-size: 1.7rem;
    }

    button:disabled {
        border-color: var(--line);
        background: #3a3240;
        color: var(--muted);
        opacity: 1;
    }

    input:disabled,
    textarea:disabled {
        background: #211a29;
        color: var(--muted);
        -webkit-text-fill-color: var(--muted);
        opacity: 1;
    }

    @media (max-width: 760px) {
        .block-container {
            padding: 1.1rem 1rem 6rem;
        }

        [data-testid="stHorizontalBlock"] {
            flex-wrap: wrap;
        }

        [data-testid="stHorizontalBlock"] > [data-testid="column"] {
            flex: 1 1 100%;
            min-width: 100%;
        }

        .hero {
            padding-top: 1rem;
        }

        [data-testid="stChatMessage"] {
            padding: 0.8rem;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if "messages" not in st.session_state:
    st.session_state.messages = []
if "profile_valid" not in st.session_state:
    st.session_state.profile_valid = False
if "user_tone" not in st.session_state:
    st.session_state.user_tone = get_args(UserInput.model_fields["tone"].annotation)[0]
if "submitted_feedback" not in st.session_state:
    st.session_state.submitted_feedback = set()


age_field = UserInput.model_fields["age"]
age_min = next(
    (
        constraint.ge
        for constraint in age_field.metadata
        if getattr(constraint, "ge", None) is not None
    ),
    None,
)
age_max = next(
    (
        constraint.le
        for constraint in age_field.metadata
        if getattr(constraint, "le", None) is not None
    ),
    None,
)
tone_options = get_args(UserInput.model_fields["tone"].annotation)


with st.sidebar:
    st.markdown(
        """
        <div class="brand-mark">
            <div class="brand-icon">
                <svg viewBox="0 0 40 40" role="img" aria-label="FaizAI logo">
                    <defs>
                        <linearGradient id="faizai-gradient" x1="0" y1="0" x2="1" y2="1">
                            <stop offset="0%" stop-color="#A78BFA"/>
                            <stop offset="100%" stop-color="#EC4899"/>
                        </linearGradient>
                    </defs>
                    <path d="M10 7h21v7H17v6h12v7H17v8h-7z" fill="url(#faizai-gradient)"/>
                </svg>
            </div>
            <div>
                <div class="brand-name">FaizAI Workspace</div>
                <div class="brand-caption">Intelligent AI Assistant</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("#### Profile & preferences")
    st.caption("Validate your profile to unlock the conversation.")

    with st.form("user_profile_form"):
        age = st.number_input(
            "Age",
            min_value=age_min,
            max_value=age_max,
            value=None,
            step=1,
            required=True,
            help=f"Allowed range: {age_min}–{age_max}.",
        )
        email = st.text_input(
            "Email",
            placeholder="you@example.com",
            required=True,
        )
        tone = st.selectbox(
            "Response tone",
            options=tone_options,
            format_func=lambda option: option.capitalize(),
        )
        submitted = st.form_submit_button(
            "Validate profile",
            type="primary",
            use_container_width=True,
        )

    if submitted:
        valid, result = validate_user_data(age, email, tone)
        st.session_state.profile_valid = valid

        if valid:
            st.session_state.user_tone = result["tone"]
            st.success("Profile validated. You’re ready to chat.")
        else:
            st.error("Please check the profile details.")
            for error in result:
                st.caption(error["msg"])

    st.divider()
    if st.session_state.profile_valid:
        st.success(f"Ready · {st.session_state.user_tone.capitalize()} tone")
    else:
        st.info("Profile validation required")


status_label = "Ready to chat" if st.session_state.profile_valid else "Profile required"
status_class = "status-ready" if st.session_state.profile_valid else ""

header_column, status_column = st.columns([4, 1], vertical_alignment="center")
with header_column:
    st.markdown(
        """
        <div class="hero">
            <div class="hero-heading">
                <svg class="hero-logo" viewBox="0 0 40 40" role="img" aria-label="FaizAI logo">
                    <defs>
                        <linearGradient id="faizai-hero-gradient" x1="0" y1="0" x2="1" y2="1">
                            <stop offset="0%" stop-color="#A78BFA"/>
                            <stop offset="100%" stop-color="#EC4899"/>
                        </linearGradient>
                    </defs>
                    <path d="M10 7h21v7H17v6h12v7H17v8h-7z" fill="url(#faizai-hero-gradient)"/>
                </svg>
                <h1>Welcome to FaizAI</h1>
            </div>
            <div class="hero-tagline">Think Beyond Limits.</div>
            <div class="hero-copy">
                Your intelligent workspace for creativity, conversations and problem-solving.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with status_column:
    st.markdown(
        f'<div class="status-pill {status_class}">'
        f'<span class="status-dot"></span>{status_label}</div>',
        unsafe_allow_html=True,
    )


def render_feedback(message: dict[str, str]) -> None:
    response_id = message["id"]

    if response_id in st.session_state.submitted_feedback:
        st.caption("Thanks — your feedback was saved.")
        return

    with st.expander("Share feedback on this response"):
        rating = st.feedback("thumbs", key=f"rating_{response_id}")
        if rating is not None:
            feedback = st.text_area(
                "What worked well, or what could be better?",
                key=f"feedback_{response_id}",
                placeholder="Optional",
                max_chars=1000,
            )
            if st.button("Submit feedback", key=f"submit_{response_id}"):
                rating_value = "positive" if rating == 1 else "negative"
                try:
                    save_feedback(
                        response_id=response_id,
                        question=message["question"],
                        response=message["content"],
                        rating=rating_value,
                        feedback=feedback,
                    )
                except (OSError, ValueError):
                    st.error("Unable to save feedback. Please try again.")
                else:
                    st.session_state.submitted_feedback.add(response_id)
                    st.rerun()


if not st.session_state.profile_valid:
    st.markdown(
        """
        <div class="empty-state">
            <div class="empty-icon">✦</div>
            <strong>Your conversation starts with your profile.</strong><br>
            Complete the profile in the sidebar, then come back here to chat.
        </div>
        """,
        unsafe_allow_html=True,
    )
elif not st.session_state.messages:
    st.markdown(
        """
        <div class="empty-state">
            <div class="empty-icon">✧</div>
            <strong>What would you like to explore?</strong><br>
            Your conversation will appear here. Responses use your selected tone.
        </div>
        """,
        unsafe_allow_html=True,
    )


for message in st.session_state.messages:
    avatar = "🤖" if message["role"] == "assistant" else "👤"
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])
        if message["role"] == "assistant" and "id" in message:
            render_feedback(message)


if st.session_state.profile_valid:
    prompt = st.chat_input("Ask FaizAI anything...")

    if prompt:
        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt,
            }
        )

        with st.chat_message("user", avatar="👤"):
            st.markdown(prompt)

        with st.chat_message("assistant", avatar="🤖"):
            with st.spinner("FaizAI is thinking…"):
                secure_prompt = (
                    f"Respond in a {st.session_state.user_tone} tone.\n\n"
                    f"User question: {prompt}"
                )
                response = generate_response(secure_prompt)
                st.markdown(response)

        st.session_state.messages.append(
            {
                "id": str(uuid4()),
                "role": "assistant",
                "question": prompt,
                "content": response,
            }
        )
        st.rerun()

st.markdown(
    '<footer class="faizai-footer">Developed by Faijan Raza · Powered by Google Gemini</footer>',
    unsafe_allow_html=True,
)
