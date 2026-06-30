import streamlit as st
from deep_translator import GoogleTranslator


class Translator:

    @staticmethod
    @st.cache_data(show_spinner=False)
    def translate(text, source, target):
        """
        Translate text using Google Translator
        """

        if not text.strip():
            return ""

        try:
            translated = GoogleTranslator(
                source=source,
                target=target
            ).translate(text)

            return translated

        except Exception as e:
            return f"Translation Error: {e}"


LANGUAGES = {
    "Auto Detect": "auto",
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "Marathi": "mr",
    "Gujarati": "gu",
    "Punjabi": "pa",
    "Bengali": "bn",
    "Urdu": "ur",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Italian": "it",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Korean": "ko",
    "Russian": "ru",
    "Arabic": "ar"
}