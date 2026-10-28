import os
from google import genai
import streamlit as st

# Initialize Google GenAI client (Ensure GEMINI_API_KEY is set in your environment variables)
client = genai.Client()

# App UI Header
st.title("📄 Customer Feedback Analyzer")
st.write("Paste your customer reviews below, one review per line.")

# Input text area for reviews
reviews_text = st.text_area(
    "Reviews",
    height=180,
    placeholder="The food was delicious but the delivery took over an hour. Not happy.\nAmazing taste and the order arrived hot and early. Will order again!",
)

# Analyze button
if st.button("Analyze"):
    if not reviews_text.strip():
        st.warning("Please enter at least one review to analyze.")
    else:
        # Split reviews by line breaks and ignore empty lines
        reviews_list = [
            line.strip()
            for line in reviews_text.strip().split("\n")
            if line.strip()
        ]

        st.write("---")
        st.subheader("Analysis Results")

        with st.spinner("Analyzing feedback with Gemini..."):
            for i, review in enumerate(reviews_list, 1):
                # Prompt instructing Gemini on how to analyze each feedback line
                prompt = f"""
                Analyze the following customer review:
                "{review}"

                Provide:
                1. Sentiment (Positive, Negative, or Mixed/Neutral)
                2. Key points/topics mentioned
                3. Brief suggested action for business improvement
                """

                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt,
                )

                # Display results cleanly in the Streamlit interface
                with st.expander(f"Review #{i}: {review[:50]}..."):
                    st.write(f"**Original Review:** {review}")
                    st.write(response.text)