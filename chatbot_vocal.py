# app.py

import streamlit as st
import nltk
from nltk.chat.util import Chat, reflections

nltk.download('punkt')

pairs = [
    [
        r"(bonjour|salut|coucou)",
        ["Salut ! Comment puis-je vous aider aujourd'hui ?", "Bonjour ! Que puis-je faire pour vous ?"]
    ],
    [
        r"comment tu t'appelles ?",
        ["Je suis un chatbot simple basé sur NLTK."]
    ],
    [
        r"(au revoir|bye|à bientôt)",
        ["Au revoir ! Passez une bonne journée.", "À bientôt !"]
    ],
    [
        r"(.*)",
        ["Je ne suis pas sûr de comprendre. Pouvez-vous reformuler ?"]
    ]
]

chatbot = Chat(pairs, reflections)

st.set_page_config(page_title="Chatbot en ligne", layout="centered")
st.title("🤖 Chatbot (Texte uniquement)")

user_input = st.text_input("Entrez votre message :")

if user_input:
    response = chatbot.respond(user_input)
    st.text_area("Réponse du chatbot :", value=response, height=100)
