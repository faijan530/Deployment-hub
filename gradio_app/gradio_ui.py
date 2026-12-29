
import os
import gradio as gr
from app.chatbot import generate_response


def chat(message, history):

    response = generate_response(message)

    return response


GRADIO_CSS = """
:root { color-scheme: dark; }
body, .gradio-container {
    background:
        radial-gradient(ellipse at 82% 0%, rgba(236, 72, 153, 0.12), transparent 34rem),
        #19141F !important;
    color: #F5EDF7;
}
.gradio-container {
    min-height: 100vh;
    --body-background-fill: #19141F;
    --background-fill-primary: #231C2B;
    --background-fill-secondary: #131019;
    --body-text-color: #F5EDF7;
    --body-text-color-subdued: #C0B4C8;
    --border-color-primary: #49394F;
    --input-background-fill: #2B2335;
    --input-background-fill-focus: #2B2335;
    --input-border-color: #49394F;
    --input-border-color-focus: #EC4899;
    --input-shadow-focus: 0 0 0 3px rgba(236, 72, 153, 0.2), rgba(0, 0, 0, 0.05) 0px 2px 4px 0px inset;
    --input-placeholder-color: #A99CB4;
    --button-primary-background-fill: #EC4899;
    --button-primary-background-fill-hover: #FF83BC;
    --button-primary-text-color: #24131D;
}
.gradio-container .block.flex,
.gradio-container .block.padded {
    border-color: #49394F;
    background-color: #231C2B;
    color: #F5EDF7;
}
.gradio-container [data-testid="block-label"] {
    border-color: #49394F;
    background-color: #231C2B;
    color: #C0B4C8;
}
.gradio-container .prose {
    color: #F5EDF7;
}
.gradio-container .user {
    border-color: #EC4899;
    background-color: #2B2335;
    color: #F5EDF7;
}
.gradio-container .user .prose {
    color: #F5EDF7;
}
.faizai-header {
    display: flex;
    align-items: center;
    gap: 1rem;
    padding: 1.4rem 0 1.2rem;
    border-bottom: 1px solid #49394F;
    margin-bottom: 1.2rem;
}
.faizai-logo {
    flex: 0 0 auto;
    width: 3rem;
    height: 3rem;
    padding: 0.45rem;
    border: 1px solid #49394F;
    border-radius: 0.9rem;
    background: #231C2B;
}
.faizai-header h1 {
    margin: 0;
    color: #F5EDF7;
    font-size: clamp(1.8rem, 5vw, 2.5rem);
    letter-spacing: -0.04em;
}
.faizai-tagline {
    margin: 0.35rem 0 0;
    color: #EC4899;
    font-weight: 650;
}
.faizai-subtitle {
    margin: 0.35rem 0 0;
    color: #C0B4C8;
}
.gradio-container textarea {
    border-color: #49394F;
    background: #2B2335;
    color: #F5EDF7;
    caret-color: #EC4899;
}
.gradio-container textarea::placeholder {
    color: #A99CB4;
    opacity: 1;
}
.gradio-container textarea:focus-visible {
    border-color: #EC4899;
    outline: 2px solid #EC4899;
}
.faizai-footer {
    padding: 1.2rem 0;
    border-top: 1px solid #49394F;
    color: #C0B4C8;
    text-align: center;
    font-size: 0.85rem;
}
@media (max-width: 600px) {
    .faizai-header { align-items: flex-start; }
    .faizai-logo { width: 2.5rem; height: 2.5rem; }
}
"""

with gr.Blocks(title="FaizAI | Intelligent AI Workspace") as demo:
    gr.HTML(
        """
        <header class="faizai-header">
            <svg class="faizai-logo" viewBox="0 0 40 40" role="img" aria-label="FaizAI logo">
                <defs>
                    <linearGradient id="faizai-gradient" x1="0" y1="0" x2="1" y2="1">
                        <stop offset="0%" stop-color="#A78BFA"/>
                        <stop offset="100%" stop-color="#EC4899"/>
                    </linearGradient>
                </defs>
                <path d="M10 7h21v7H17v6h12v7H17v8h-7z" fill="url(#faizai-gradient)"/>
            </svg>
            <div>
                <h1>Welcome to FaizAI</h1>
                <p class="faizai-tagline">Think Beyond Limits.</p>
                <p class="faizai-subtitle">Your intelligent workspace for creativity, conversations and problem-solving.</p>
            </div>
        </header>
        """
    )
    gr.ChatInterface(
        fn=chat,
        textbox=gr.Textbox(placeholder="Ask FaizAI anything..."),
    )
    gr.HTML(
        '<footer class="faizai-footer">Developed by Faijan Raza · Powered by Google Gemini</footer>'
    )
if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860)),
        footer_links=[],
        css=GRADIO_CSS,
    )
