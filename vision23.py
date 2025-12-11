from dotenv import load_dotenv
import os
import google.generativeai as genai
import streamlit as st

# Load .env file
load_dotenv()

# Configure Gemini with API key
genai.configure(api_key="AIzaSyC-jsMEROFGHTZYVCEvijOabVaV0ZbSkn0")


def get_gemini_response(question, image=None):
    model = genai.GenerativeModel("gemini-1.5-flash")  # ✅ correct model
    if image:
        response = model.generate_content([question, image])
    else:
        response = model.generate_content(question)
    return response.text

st.title("Gemini Vision Demo")
input = st.text_input("Ask something about the image:")
uploaded_image = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])

if st.button("Submit"):
    if uploaded_image is not None:
        import PIL.Image
        image = PIL.Image.open(uploaded_image)
        st.image(image)
        st.write("Response:", get_gemini_response(input, image))
    else:
        st.write("Response:", get_gemini_response(input))
