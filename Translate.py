import streamlit as st
from google import genai
client = genai.Client(api_key="AIzaSyDSZqrn0TgSqIQs1XvvN0xQu3Zm8A33UQE")
st.title("GEMINI TRANSLATOR")
language = st.selectbox(
    "Choose language",
    ["Hindi", "Telugu", "Odia", "Tamil", "Kannada"]
)
def inputs(input_text):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[f"""
        strict rules to follow
        -Write the input language as 'Input language:'
        -Output format:
        -### Translated output
        -Then translate {input_text} into {language}.
        """
]
    )
    return response.text
col1, col2 = st.columns(2)
with col1:
    input_text = st.text_area("Enter a text to translate:")
if st.button("Translate"):
    if input_text:
        with st.spinner("Translating..."):
            translator = inputs(input_text)
            with col2:
                st.write(translator)
    else:
        st.warning("Please enter the text to translate!")

