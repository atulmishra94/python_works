from google import genai
from google.genai import types

# Create Gemini client
client = genai.Client(api_key="YOUR_GEMINI_API_KEY")

# Start a fresh conversation
conversation = []


def chat(user_message):
    """
    Send a message to Gemini while keeping the complete
    conversation history in memory.
    """

    # Add user's message to conversation
    conversation.append({
        "role": "user",
        "parts": [{"text": user_message}]
    })

    # Generate response using the entire conversation
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=conversation
    )

    # Get Gemini's response
    assistant_message = response.text

    # Store Gemini's response in conversation memory
    conversation.append({
        "role": "model",
        "parts": [{"text": assistant_message}]
    })

    return assistant_message


# --------------------------------------------------
# Test the movie recommendation chatbot
# --------------------------------------------------

print(chat(
    "I love sci-fi and thrillers, but I can't stand horror movies."
))

print("\n" + "-" * 60 + "\n")

print(chat(
    "Suggest me a movie to watch tonight."
))

print("\n" + "-" * 60 + "\n")

print(chat(
    "Why did you pick that one?"
))