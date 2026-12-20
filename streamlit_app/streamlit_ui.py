import streamlit as st

from uuid import uuid4
from app.chatbot import generate_response
from app.guardrails import validate_user_data
from app.feedback_logger import save_feedback


st.set_page_config(
    page_title="Secure Gemini AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Secure Gemini AI Chatbot")

st.write("Chat securely with Gemini and rate AI responses.")


if "messages" not in st.session_state:
    st.session_state.messages = []

if "profile_valid" not in st.session_state:
    st.session_state.profile_valid = False

if "user_tone" not in st.session_state:
    st.session_state.user_tone = "friendly"

if "submitted_feedback" not in st.session_state:
    st.session_state.submitted_feedback = set()


st.sidebar.header("User Profile")

with st.sidebar.form("user_profile_form"):

    age = st.number_input(
        "Your Age",
        min_value=0,
        max_value=120,
        value=25
    )

    email = st.text_input("Your Email")

    tone = st.selectbox(
        "Response Tone",
        ["friendly", "professional", "formal"]
    )

    submitted = st.form_submit_button("Validate Profile")

    if submitted:

        valid, result = validate_user_data(age, email, tone)

        if valid:

            st.session_state.profile_valid = True
            st.session_state.user_tone = result["tone"]

            st.sidebar.success("Profile validated successfully!")

        else:

            st.session_state.profile_valid = False

            st.sidebar.error("Profile validation failed.")

            for error in result:
                st.sidebar.write(error["msg"])


if st.session_state.profile_valid:
    st.sidebar.success("Security checks passed.")
else:
    st.sidebar.warning("Please validate your profile first.")


def render_feedback(message):

    response_id = message["id"]

    if response_id in st.session_state.submitted_feedback:

        st.caption("✓ Feedback submitted")

        return

    rating = st.feedback(
        "thumbs",
        key=f"rating_{response_id}"
    )

    if rating is not None:

        feedback = st.text_area(
            "Why was this response good or bad?",
            key=f"feedback_{response_id}",
            placeholder="Optional feedback...",
            max_chars=1000
        )

        if st.button(
            "Submit Feedback",
            key=f"submit_{response_id}"
        ):

            rating_value = "positive" if rating == 1 else "negative"

            try:

                save_feedback(
                    response_id=response_id,
                    question=message["question"],
                    response=message["content"],
                    rating=rating_value,
                    feedback=feedback
                )

                st.session_state.submitted_feedback.add(response_id)

                st.rerun()

            except (OSError, ValueError):

                st.error("Unable to save feedback. Please try again.")


for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant":

            if "id" in message and "question" in message:
                render_feedback(message)


if not st.session_state.profile_valid:

    st.info("Complete your profile validation before chatting.")

else:

    prompt = st.chat_input("Ask your question...")

    if prompt:

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):

            with st.spinner("Gemini is thinking..."):

                secure_prompt = (
                    f"Respond in a {st.session_state.user_tone} tone.\n\n"
                    f"User question: {prompt}"
                )

                response = generate_response(secure_prompt)

                st.markdown(response)

        st.session_state.messages.append({
            "id": str(uuid4()),
            "role": "assistant",
            "question": prompt,
            "content": response
        })

        st.rerun()