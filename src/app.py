import streamlit as st
import json
import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic(api_key=os.getenv('ANTHROPIC_API_KEY'))

with open('results.json', 'r') as f:
    results = json.load(f)

SYSTEM_PROMPT = f"""You are a campaign analytics assistant for a retail bank's marketing team.
You have access to Q3 campaign data: {json.dumps(results)}
Answer concisely using only this data. Be specific with numbers."""

st.title("Campaign Analytics Assistant")
st.caption("Ask questions about Q3 credit card campaign performance")

if "messages" not in st.session_state:
    st.session_state.messages = []    
#st.session_state Streamlit's way of remembering things between interactions — without it, every time a user types something the whole app restarts from scratch and forgets the conversation.

for message in st.session_state.messages:
    with st.chat_message(message["role"]): 
        st.markdown(message["content"])
#st.chat_message("user") renders a chat bubble styled as the user. 

if prompt := st.chat_input("Ask about campaign performance..."):
#st.chat_input renders the input box at the bottom.
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    response = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=500,
        system=SYSTEM_PROMPT,
        messages=st.session_state.messages
    )
    
    reply = response.content[0].text
    
    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)