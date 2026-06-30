from gtts import gTTS
import tempfile
import os
import streamlit as st
from utils import get_stats


def load_css():
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def show_sidebar():
    with st.sidebar:

        st.markdown(
            """
            <div style="text-align:center;padding-top:10px;">
                <h1>🌍</h1>
                <h2>LinguaVerse AI</h2>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("---")

        page = st.radio(
            "",
            [
                "🏠 Translator",
                "📜 History",
                "⭐ Favorites",
                "ℹ About"
            ]
        )

        st.markdown("---")

        stats = get_stats()

        st.metric(
            "Translations",
            stats["translations"]
        )

        st.metric(
            "Characters",
            stats["characters"]
        )

        st.metric(
            "Favorites",
            stats["favorites"]
        )

        st.markdown("---")

        st.info(
            """
💡 **Language Tip**

Use **Auto Detect** if you don't know the source language.
"""
        )

        st.markdown("---")

        st.caption("Made with ❤️ using Streamlit")

    return page


def hero():

    st.markdown(
        """
<div class="hero">

<h1>🌍 LinguaVerse AI</h1>

<p>
Translate without borders using AI powered language translation.
</p>

</div>
""",
        unsafe_allow_html=True
    )
# -------------------------------
# TRANSLATOR UI
# -------------------------------

def translator_card(languages):

    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.subheader("✨ Translate Your Text")

    text = st.text_area(
        "",
        placeholder="Type or paste your text here...",
        height=220
    )

    col1, col2, col3 = st.columns([5,1,5])

    with col1:
        source = st.selectbox(
            "From",
            list(languages.keys()),
            index=0
        )

    with col2:
        st.write("")
        st.write("")
        swap = st.button("⇄")

    with col3:
        target = st.selectbox(
            "To",
            list(languages.keys()),
            index=1
        )

    if swap:

        source, target = target, source

    st.markdown("</div>", unsafe_allow_html=True)

    return text, source, target


# -------------------------------
# TRANSLATION OUTPUT
# -------------------------------

def translation_output(result, language_code):

    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.subheader("🌍 Translation")

    st.code(result, language=None)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.download_button(
            "⬇ Download",
            result,
            file_name="translation.txt"
        )

    with c2:
        st.button(
            "📋 Copy",
            disabled=True
        )

    with c3:
        if st.button("🔊 Speak"):
            try:
                tts = gTTS(
                    text=result,
                    lang=language_code
                )

                temp_file = tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".mp3"
                )

                tts.save(temp_file.name)

                with open(temp_file.name, "rb") as audio:
                    st.audio(audio.read())

                os.remove(temp_file.name)

            except Exception as e:
                st.error(f"Speech Error: {e}")

    st.markdown("</div>", unsafe_allow_html=True)

# -------------------------------
# STATS CARDS
# -------------------------------

def stats_cards():

    stats = get_stats()

    c1, c2, c3 = st.columns(3)

    with c1:

        st.metric(
            "Translations",
            stats["translations"]
        )

    with c2:

        st.metric(
            "Characters",
            stats["characters"]
        )

    with c3:

        st.metric(
            "Favorites",
            stats["favorites"]
        )
# -------------------------------
# HISTORY PAGE
# -------------------------------

def history_page():

    st.title("📜 Translation History")

    if len(st.session_state.history) == 0:

        st.info("No translations yet.")

        return

    for item in st.session_state.history:

        with st.expander(
            f"{item['time']} | {item['source']} ➜ {item['target']}"
        ):

            st.markdown("**Original Text**")

            st.write(item["original"])

            st.markdown("---")

            st.markdown("**Translated Text**")

            st.success(item["translated"])


# -------------------------------
# FAVORITES PAGE
# -------------------------------

def favorites_page():

    st.title("⭐ Favorite Translations")

    if len(st.session_state.favorites) == 0:

        st.info("No favorites added yet.")

        return

    for text in st.session_state.favorites:

        st.success(text)


# -------------------------------
# ABOUT PAGE
# -------------------------------

def about_page():

    st.markdown(
        """
# 🌍 LinguaVerse AI

An elegant AI-powered language translator built with:

- 🐍 Python
- 🎈 Streamlit
- 🌐 Google Translator

---

### ✨ Features

✅ Auto Language Detection

✅ 20+ Languages

✅ Translation History

✅ Favorite Translations

✅ Download Translation

✅ Premium Glassmorphism UI

✅ AI Inspired Dashboard

---

### 👨‍💻 Developed for

**CodeAlpha Artificial Intelligence Internship**
"""
    )


# -------------------------------
# FOOTER
# -------------------------------

def footer():

    st.markdown(
        """
<div class="footer">

Made with ❤️ using Streamlit | LinguaVerse AI © 2026

</div>
""",
        unsafe_allow_html=True
    )