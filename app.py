import streamlit as st
from src.meme_pipeline import create_meme

st.set_page_config(page_title="AI Meme Generator", layout="centered")

st.title("🔥 AI Meme Generator")
st.write("Generate funny memes from news headlines")

# Input
headline = st.text_input("Enter News Headline")

# Button
if st.button("Generate Meme"):
    if headline.strip() == "":
        st.warning("Please enter a headline")
    else:
        try:
            with st.spinner("Generating memes... 😂"):
                memes = create_meme(headline)

            st.success("Here are your memes 👇")

            # Display all generated memes
            for i, meme in enumerate(memes):
                st.image(meme, caption=f"Meme {i+1}", use_container_width=True)

        except Exception as e:
            st.error(f"Error: {e}")