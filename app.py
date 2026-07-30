import streamlit as st
from services.llm_service import ask_ai
from services.retriever import retrieve_products

st.set_page_config(
    page_title="ElectroAI",
    layout="wide"
)

st.title("🛒 ElectroAI")
st.subheader("AI Electronics Shopping Assistant")

# ------------------------
# Session State
# ------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ------------------------
# Display Chat History
# ------------------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ------------------------
# Chat Input
# ------------------------
prompt = st.chat_input("Ask me about electronics...")

if prompt:

    # Store user message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # ------------------------
    # Build Retrieval Context
    # ------------------------
    conversation = ""

    # Use last 6 messages (3 user + 3 assistant)
    for message in st.session_state.messages[-6:]:
        conversation += f"{message['role']}: {message['content']}\n"

    # ------------------------
    # Retrieve Products
    # ------------------------
    with st.chat_message("assistant"):
        with st.spinner("Searching products..."):

            retrieved_products = retrieve_products(conversation)

            response = ask_ai(
                user_query=conversation,
                retrieved_products=retrieved_products
            )

            st.markdown(response)

    # Store assistant response
    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )