
import os
import gradio as gr
from app.chatbot import generate_response


def chat(message, history):

    response = generate_response(message)

    return response


demo = gr.ChatInterface(
    fn=chat,
    title="Gemini AI Chatbot",
    description="Ask anything and get answers from Gemini."
)


if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860))
    )
