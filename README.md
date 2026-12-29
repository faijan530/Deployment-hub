# FaizAI

**Think Beyond Limits.**

Your intelligent workspace for creativity, conversations and problem-solving.

FaizAI provides Gradio and Streamlit interfaces for the existing Google Gemini-powered assistant.

## Run the Gradio interface

1. Create and activate a Python virtual environment.
2. Install the project requirements:

   ```powershell
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and set `GEMINI_API_KEY` to your Google AI Studio API key.
4. Start the app:

   ```powershell
   python app.py
   ```

The Gradio interface is available at `http://localhost:7860`.

## Run the Streamlit interface

With Streamlit installed in the active environment, run:

```powershell
streamlit run streamlit_app/streamlit_ui.py
```

The Streamlit interface is available at `http://localhost:8501`.

Both interfaces use the same assistant, profile/security checks, and existing Gemini integration.
