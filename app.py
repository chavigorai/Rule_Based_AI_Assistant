import streamlit as st
from datetime import datetime
import random
import string

st.set_page_config(
    page_title="Rule-Based AI Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Rule-Based AI Assistant")
st.write("A simple Python-based AI Assistant")

st.divider()

name = st.text_input("Enter your name")

if name:
    st.success(f"Hello, {name}! 👋")

    option = st.selectbox(
        "Choose an option",
        [
            "Select",
            "Greeting",
            "Date & Time",
            "About AI",
            "Calculator",
            "Joke",
            "Password Generator",
            "Motivational Quote"
        ]
    )

    if option == "Greeting":
        st.info(f"Hello {name}! 😊 Have a great day!")

    elif option == "Date & Time":
        now = datetime.now()
        st.info(f"📅 Date: {now.strftime('%d-%m-%Y')}")
        st.info(f"⏰ Time: {now.strftime('%I:%M:%S %p')}")

    elif option == "About AI":
        st.info(
            "🤖 Artificial Intelligence (AI) enables computers "
            "to perform tasks that normally require human intelligence."
        )

    elif option == "Calculator":
        num1 = st.number_input("Enter first number", value=0.0)
        num2 = st.number_input("Enter second number", value=0.0)

        operation = st.selectbox(
            "Select operation",
            ["Addition", "Subtraction", "Multiplication", "Division"]
        )

        if st.button("Calculate"):
            if operation == "Addition":
                st.success(f"Result: {num1 + num2}")

            elif operation == "Subtraction":
                st.success(f"Result: {num1 - num2}")

            elif operation == "Multiplication":
                st.success(f"Result: {num1 * num2}")

            elif operation == "Division":
                if num2 != 0:
                    st.success(f"Result: {num1 / num2}")
                else:
                    st.error("Cannot divide by zero.")

    elif option == "Joke":
        jokes = [
            "Why did the computer go to the doctor? Because it had a virus! 😂",
            "Why was the computer cold? It left its Windows open! 😄",
            "Why did the programmer quit? Because he didn't get arrays! 😂"
        ]
        st.info("😂 " + random.choice(jokes))

    elif option == "Password Generator":
        length = st.slider("Password length", 6, 20, 10)

        if st.button("Generate Password"):
            characters = string.ascii_letters + string.digits + "!@#$%^&*"
            password = "".join(
                random.choice(characters) for _ in range(length)
            )
            st.success(f"🔐 Password: `{password}`")

    elif option == "Motivational Quote":
        quotes = [
            "Believe in yourself. 💪",
            "Success comes from consistent effort. 🌟",
            "Don't stop learning. 🚀",
            "Your future depends on what you do today. ✨"
        ]
        st.success("💪 " + random.choice(quotes))