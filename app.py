
import streamlit as st

from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

from studybuddy.llm import get_llm
from studybuddy.chains import study_chain, make_flashcards

from studybuddy.loaders import load_all
from studybuddy.chains import summarise_stuff, summarise_map_reduce

from studybuddy.rag import rag_chain
from studybuddy.kb import get_retriever
# -----------------------------
# StudyBuddy Persona
# -----------------------------

SYSTEM_PROMPT = """
You are StudyBuddy, a friendly AI study assistant for students.

Rules:
- Be patient, encouraging, and supportive.
- Explain difficult concepts in beginner-friendly language.
- Keep explanations clear and concise.
- Encourage learning and understanding.
- Do not invent facts when unsure.
- Use previous messages to remember what the learner shared.
- End explanations with one short check-your-understanding question.
"""


# -----------------------------
# Streamlit Page Configuration
# -----------------------------

st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="📚",
    layout="wide"
)


# -----------------------------
# Initialize Session State
# -----------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "flashcards" not in st.session_state:
    st.session_state.flashcards = None

if "explanation" not in st.session_state:
    st.session_state.explanation = None

if "notes_summary" not in st.session_state:
    st.session_state.notes_summary = None
    
# -----------------------------
# Sidebar
# -----------------------------

st.sidebar.title("📚 StudyBuddy")

st.sidebar.write("Your AI-powered study assistant")

mode = st.sidebar.radio(
    "Choose mode",
    ["Chat", "Explain", "Flashcards", "Ask my notes"]
)

topic = st.sidebar.text_input(
    "Enter a topic",
    placeholder="e.g. Prompt Templates"
)


if st.sidebar.button("Explain", use_container_width=True):
    if topic.strip():
        with st.spinner("Preparing your explanation..."):
            st.session_state.explanation = study_chain.invoke(
                {"level": "college", "topic": topic}
            )
        st.session_state.messages = []
    else:
        st.sidebar.warning("Please enter a topic first.")


if st.sidebar.button("Flashcards", use_container_width=True):
    if topic.strip():
        with st.spinner("Generating flashcards..."):
            st.session_state.flashcards = make_flashcards(topic)
        st.session_state.messages = []
    else:
        st.sidebar.warning("Please enter a topic first.")


if st.sidebar.button("Clear Chat", use_container_width=True):
    st.session_state.messages = []

if st.sidebar.button(
    "Summarise my notes",
    use_container_width=True
):
    try:
        with st.spinner("Loading and summarising your notes..."):
            docs = load_all("data")

            if not docs:
                st.sidebar.warning(
                    "No PDF or TXT documents found in data/."
                )
            else:
                total_chars = sum(
                    len(doc.page_content) for doc in docs
                )

                if total_chars <= 8000:
                    summary = summarise_stuff(docs)
                else:
                    summary = summarise_map_reduce(docs)

                st.session_state.notes_summary = summary

    except Exception as error:
        st.sidebar.error(f"Error: {error}")
        
# -----------------------------
# Main App
# -----------------------------

st.title("📚 StudyBuddy AI")
st.caption("Your friendly AI study assistant")

st.write(
    "Learn topics, revise concepts, and practice with AI-generated flashcards."
)


# -----------------------------
# Explain Mode
# -----------------------------

if mode == "Explain":

    st.subheader("💡 Explain a Topic")

    if st.session_state.explanation:
        st.markdown(st.session_state.explanation)

    else:
        st.info(
            "Enter a topic in the sidebar and click Explain "
            "to generate an explanation and revision points."
        )

if st.session_state.notes_summary:

    st.subheader("📚 Summary of Your Study Notes")

    st.markdown(
        st.session_state.notes_summary
    )
    
# -----------------------------
# Flashcards Mode
# -----------------------------

elif mode == "Flashcards":

    st.subheader("📝 Your Flashcards")

    if st.session_state.flashcards:

        for i, card in enumerate(
            st.session_state.flashcards.cards,
            start=1
        ):

            with st.expander(f"Flashcard {i}: {card.question}"):
                st.write("**Answer:**")
                st.write(card.answer)

    else:
        st.info(
            "Enter a topic in the sidebar and click Flashcards "
            "to generate five revision cards."
        )


# -----------------------------
# Chat Mode
# -----------------------------

elif mode == "Ask my notes":

    st.subheader("Ask StudyBuddy about your notes")

    st.write(
        "Ask a question based on your PDFs and text files. "
        "StudyBuddy will retrieve relevant passages and "
        "answer using your knowledge base."
    )

    question = st.chat_input(
        "Ask a question from your notes..."
    )

    if question:

        with st.spinner("Searching your notes..."):

            answer = rag_chain.invoke(question)

        st.chat_message("user").write(question)

        with st.chat_message("assistant"):
            st.markdown(answer)

            # Show retrieved documents and metadata
            with st.expander("View retrieved sources"):

                docs = get_retriever(k=4).invoke(question)

                for i, doc in enumerate(docs, start=1):

                    source = doc.metadata.get(
                        "source", "Unknown source"
                    )

                    page = doc.metadata.get("page")

                    if page is not None:
                        page = page + 1
                    else:
                        page = "N/A"

                    st.markdown(
                        f"**Source {i}:** `{source}`  \n"
                        f"**Page:** {page}"
                    )

                    st.write(doc.page_content)

                    st.divider()

elif mode == "Chat":

    st.subheader("💬 Chat with StudyBuddy")

    # Display previous conversation
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.write(message["content"])

    # Get new user message
    user_input = st.chat_input(
        "Ask me anything you are studying..."
    )

    if user_input:

        # Save and display user message
        st.session_state.messages.append(
            {
                "role": "user",
                "content": user_input
            }
        )

        with st.chat_message("user"):
            st.write(user_input)

        # Convert Streamlit history into LangChain messages
        langchain_history = [
            SystemMessage(content=SYSTEM_PROMPT)
        ]

        for message in st.session_state.messages[-10:]:

            if message["role"] == "user":
                langchain_history.append(
                    HumanMessage(content=message["content"])
                )

            elif message["role"] == "assistant":
                langchain_history.append(
                    AIMessage(content=message["content"])
                )

        # Generate AI reply
        with st.chat_message("assistant"):

            with st.spinner("StudyBuddy is thinking..."):

                reply = get_llm().invoke(
                    langchain_history
                ).content

            st.write(reply)

        # Save AI reply
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": reply
            }
        )

