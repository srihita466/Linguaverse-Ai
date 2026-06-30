from datetime import datetime
import streamlit as st


# -------------------------------
# SESSION STATE INITIALIZATION
# -------------------------------

def initialize_session():
    """Initialize all Streamlit session state variables."""

    defaults = {
        "history": [],
        "favorites": [],
        "translation_count": 0,
        "character_count": 0,
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


# -------------------------------
# SAVE HISTORY
# -------------------------------

def save_translation(source, target, original, translated):

    data = {
        "time": datetime.now().strftime("%d %b %Y | %I:%M %p"),
        "source": source,
        "target": target,
        "original": original,
        "translated": translated
    }

    st.session_state.history.insert(0, data)

    st.session_state.translation_count += 1
    st.session_state.character_count += len(original)


# -------------------------------
# FAVORITES
# -------------------------------

def add_favorite(text):

    if text and text not in st.session_state.favorites:
        st.session_state.favorites.append(text)


# -------------------------------
# CLEAR HISTORY
# -------------------------------

def clear_history():

    st.session_state.history = []


# -------------------------------
# STATS
# -------------------------------

def get_stats():

    return {
        "translations": st.session_state.translation_count,
        "characters": st.session_state.character_count,
        "favorites": len(st.session_state.favorites)
    }