import streamlit as st
from googletrans import Translator
from gtts import gTTS

translator = Translator()

st.title("🌐 Language Translation Tool")

text = st.text_area("Enter Text")

languages = {
    "Hindi": "hi",
    "English": "en",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Marathi": "mr",
    "Japanese": "ja",
    "Chinese": "zh-cn"
}

target_language = st.selectbox(
    "Select Target Language",
    list(languages.keys())
)

if st.button("Translate"):
    translated = translator.translate(
        text,
        dest=languages[target_language]
    )

    st.subheader("Translated Text")
    st.success(translated.text)

    # Text to Speech
    tts = gTTS(
        text=translated.text,
        lang=languages[target_language]
    )

    tts.save("translated.mp3")

    audio_file = open("translated.mp3", "rb")
    st.audio(audio_file.read())