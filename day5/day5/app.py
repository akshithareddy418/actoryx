import streamlit as st
from agent import run_agent

st.set_page_config(
    page_title="AI Campus Energy Assistant",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ AI Campus Energy Assistant")

st.write(
    "Ask questions about campus electricity consumption, "
    "solar generation and energy savings."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask your energy question...")

if question:
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Analyzing campus energy data..."):
            answer = run_agent(question)
            st.write(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )
