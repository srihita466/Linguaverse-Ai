import streamlit as st

from translator import Translator, LANGUAGES
from utils import (
    initialize_session,
    save_translation,
    add_favorite
)

from ui import (
    load_css,
    show_sidebar,
    hero,
    translator_card,
    translation_output,
    stats_cards,
    history_page,
    favorites_page,
    about_page,
    footer
)

# -----------------------------
# PAGE CONFIG
# -----------------------------

st.set_page_config(
    page_title="LinguaVerse AI",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# INITIALIZE
# -----------------------------

initialize_session()
load_css()

# -----------------------------
# SIDEBAR
# -----------------------------

page = show_sidebar()

# =============================
# TRANSLATOR PAGE
# =============================

if page == "🏠 Translator":

    hero()
    stats_cards()

    text, source, target = translator_card(LANGUAGES)

    if st.button("🚀 Translate", use_container_width=True):

        if not text.strip():

            st.warning("Please enter some text.")

        else:

            with st.spinner("🌍 Translating..."):

                translated = Translator.translate(
                    text,
                    LANGUAGES[source],
                    LANGUAGES[target]
                )

            save_translation(
                source,
                target,
                text,
                translated
            )

            st.session_state["latest_translation"] = translated
            st.session_state["target_language"] = target

    if "latest_translation" in st.session_state:

        translation_output(
            st.session_state["latest_translation"],
            LANGUAGES[
                st.session_state["target_language"]
            ]
        )

        col1, col2 = st.columns(2)

        with col1:

            if st.button("⭐ Add to Favorites"):

                add_favorite(
                    st.session_state["latest_translation"]
                )

                st.success("Added to Favorites!")

        with col2:

            st.download_button(
                "📥 Download Translation",
                st.session_state["latest_translation"],
                file_name="translation.txt"
            )

# =============================
# HISTORY
# =============================

elif page == "📜 History":

    history_page()

# =============================
# FAVORITES
# =============================

elif page == "⭐ Favorites":

    favorites_page()

# =============================
# ABOUT
# =============================

elif page == "ℹ About":

    about_page()

footer()