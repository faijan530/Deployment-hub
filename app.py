
import os

import gradio as gr
from app.chatbot import generate_response


def respond(message, history):
    text = (message or "").strip()
    history = list(history or [])

    if not text:
        yield "", history, gr.update(visible=False), gr.update(interactive=True)
        return

    # Show user message and spinner immediately
    history.append({"role": "user", "content": text})
    yield "", history, gr.update(visible=True), gr.update(interactive=False)

    # Generate AI response
    try:
        reply = generate_response(text)
    except Exception as error:
        reply = f"Error: {error}"

    history.append({"role": "assistant", "content": reply})
    yield "", history, gr.update(visible=False), gr.update(interactive=True)


def clear_chat():
    return "", [], gr.update(visible=False), gr.update(interactive=True)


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
    --code-background-fill: #120E18;
    --block-background-fill: #231C2B;
    --neutral-100: #2B2335;
    --neutral-200: #382D44;
    --neutral-300: #49394F;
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
/* Fix visibility of Gradio "processing | X.Xs" status overlay */
.gradio-container .wrap,
.gradio-container .wrap.default,
.gradio-container .wrap.full,
.gradio-container .wrap.minimal,
.gradio-container .translucent,
.gradio-container .eta-bar,
.gradio-container .progress-level,
.gradio-container .meta-text,
.gradio-container .meta-text-center,
.gradio-container .progress-text {
    background-color: #231C2B !important;
    background: #231C2B !important;
    color: #F5EDF7 !important;
    border-color: #49394F !important;
}
.gradio-container .eta-bar,
.gradio-container .progress-bar {
    background-color: rgba(236, 72, 153, 0.25) !important;
}
.gradio-container .wrap span,
.gradio-container .meta-text span,
.gradio-container .progress-text span {
    color: #F5EDF7 !important;
}
/* Fix visibility of Gradio 6 code blocks (.md pre) and inline code */
.gradio-container .md div[class*="code_wrap"],
.gradio-container div[class*="code_wrap"],
.gradio-container .md pre,
.gradio-container pre,
.gradio-container .prose pre {
    background: #120E18 !important;
    background-color: #120E18 !important;
    border: 1px solid #49394F !important;
    border-radius: 10px !important;
    color: #F5EDF7 !important;
}
.gradio-container .md pre code,
.gradio-container pre code,
.gradio-container .prose pre code {
    background: transparent !important;
    color: #F5EDF7 !important;
}
.gradio-container .md :not(pre) > code,
.gradio-container :not(pre) > code,
.gradio-container .prose :not(pre) > code {
    background: #2B2335 !important;
    color: #F9A8D4 !important;
    border: 1px solid #49394F !important;
    border-radius: 5px !important;
    padding: 0.1rem 0.35rem !important;
}
/* Dark-mode syntax highlighting tokens inside code blocks */
.gradio-container .md .token.comment,
.gradio-container .md .token.prolog,
.gradio-container .md .token.cdata { color: #8B7FA0 !important; }
.gradio-container .md .token.doctype,
.gradio-container .md .token.punctuation,
.gradio-container .md .token.entity { color: #D8CCE0 !important; }
.gradio-container .md .token.attr-name,
.gradio-container .md .token.class-name,
.gradio-container .md .token.boolean,
.gradio-container .md .token.constant,
.gradio-container .md .token.number,
.gradio-container .md .token.atrule { color: #F59E0B !important; }
.gradio-container .md .token.keyword { color: #C084FC !important; }
.gradio-container .md .token.property,
.gradio-container .md .token.tag,
.gradio-container .md .token.symbol,
.gradio-container .md .token.deleted,
.gradio-container .md .token.important { color: #FB7185 !important; }
.gradio-container .md .token.selector,
.gradio-container .md .token.string,
.gradio-container .md .token.char,
.gradio-container .md .token.builtin,
.gradio-container .md .token.inserted,
.gradio-container .md .token.regex,
.gradio-container .md .token.attr-value,
.gradio-container .md .token.attr-value > .token.punctuation { color: #86EFAC !important; }
.gradio-container .md .token.variable,
.gradio-container .md .token.operator,
.gradio-container .md .token.function { color: #7DD3FC !important; }
.gradio-container .md .token.url { color: #67E8F9 !important; }

/* Copy button inside code blocks */
.gradio-container div[class*="code_wrap"] > button,
.gradio-container .code_wrap button,
.gradio-container .copy_code_button {
    color: #C0B4C8 !important;
    background: #231C2B !important;
    border-bottom-left-radius: 6px !important;
}
.gradio-container div[class*="code_wrap"] > button:hover,
.gradio-container .code_wrap button:hover,
.gradio-container .copy_code_button:hover {
    color: #EC4899 !important;
}
/* Animated spinner while FaizAI generates a response */
.faizai-loading {
    display: flex;
    align-items: center;
    gap: 0.65rem;
    padding: 0.65rem 1rem;
    margin: 0.4rem 0;
    background: #231C2B;
    border: 1px solid #49394F;
    border-radius: 10px;
    color: #F5EDF7;
    font-size: 0.92rem;
    font-weight: 500;
}
.faizai-spinner {
    width: 18px;
    height: 18px;
    border: 2.5px solid rgba(236, 72, 153, 0.28);
    border-top-color: #EC4899;
    border-radius: 50%;
    animation: faizai-spin 0.75s linear infinite;
    flex-shrink: 0;
}
@keyframes faizai-spin {
    to { transform: rotate(360deg); }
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
    chatbot = gr.Chatbot(
        height=440,
        show_label=False,
    )
    loading_indicator = gr.HTML(
        '<div class="faizai-loading"><span class="faizai-spinner"></span><span>FaizAI is thinking…</span></div>',
        visible=False,
    )
    with gr.Row():
        msg = gr.Textbox(
            placeholder="Ask FaizAI anything and press Enter or click Send...",
            show_label=False,
            lines=1,
            scale=6,
            container=False,
        )
        send_btn = gr.Button("Send ➤", variant="primary", scale=1, min_width=110)
        clear_btn = gr.Button("Clear", variant="secondary", scale=0, min_width=85)

    msg.submit(
        fn=respond,
        inputs=[msg, chatbot],
        outputs=[msg, chatbot, loading_indicator, send_btn],
        show_progress="hidden",
    )
    send_btn.click(
        fn=respond,
        inputs=[msg, chatbot],
        outputs=[msg, chatbot, loading_indicator, send_btn],
        show_progress="hidden",
    )
    clear_btn.click(
        fn=clear_chat,
        inputs=None,
        outputs=[msg, chatbot, loading_indicator, send_btn],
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
