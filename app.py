import streamlit as st
from google import genai

# Page settings
st.set_page_config(
    page_title="AI Message Assistant",
    page_icon="✉️",
    layout="centered"
)

# Application heading
st.title("✉️ AI Message & Email Assistant")
st.subheader("Write better. Communicate smarter.")
st.write("Your personal AI writing assistant!")

# API key
api_key = st.text_input(
    "Enter your Gemini API Key",
    type="password"
)

# Choose a task
task = st.selectbox(
    "What would you like to do?",
    [
        "Generate a professional message",
        "Write an email",
        "Correct grammar",
        "Make my message polite",
        "Make my message shorter"
    ]
)

# User input
user_text = st.text_area(
    "Enter your message or instructions:",
    height=160,
    placeholder="Type your message here..."
)

# Generate button
if st.button("✨ Generate with AI", use_container_width=True):

    if not api_key:
        st.warning("Please enter your Gemini API key.")

    elif not user_text.strip():
        st.warning("Please enter some text first.")

    else:
        try:
            client = genai.Client(api_key=api_key)

            prompt = f"""
            You are a helpful AI writing assistant.

            Task: {task}

            User's text:
            {user_text}

            Provide a clear, natural and grammatically
            correct result. Do not invent facts.
            """

            with st.spinner("AI is preparing your result..."):
                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=prompt
                )

            st.success("Your result is ready!")

            st.subheader("Your AI Generated Result")
            st.write(response.text)

            st.download_button(
                "Download Result",
                data=response.text,
                file_name="my_message.txt",
                mime="text/plain"
            )

        except Exception as e:
            st.error(f"Something went wrong. Please check your API key and try again.")

st.divider()
st.caption("AI Message Assistant | Developed by You ❤️")