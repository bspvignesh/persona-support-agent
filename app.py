import streamlit as st

from src.classifier import classify_persona
from src.rag_pipeline import LocalRAGPipeline
from src.generator import generate_adaptive_response
from src.escalator import should_escalate
from src.handoff import generate_handoff

# --------------------------------------------------
# Page Config
# --------------------------------------------------

st.set_page_config(
    page_title="Persona Support Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Persona-Adaptive Customer Support Agent")

st.markdown("""
AI Support Agent powered by:

- Persona Detection
- Retrieval Augmented Generation (RAG)
- Adaptive Response Generation
- Human Escalation Workflow
""")

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

with st.sidebar:

    st.header("Controls")

    if st.button("🗑️ Clear Chat"):
        st.session_state.history = []
        st.rerun()

# --------------------------------------------------
# Session State
# --------------------------------------------------

if "history" not in st.session_state:
    st.session_state.history = []

# --------------------------------------------------
# Display Previous Chat
# --------------------------------------------------

for item in st.session_state.history:

    with st.chat_message(item["role"]):
        st.write(item["message"])

# --------------------------------------------------
# Initialize RAG
# --------------------------------------------------

rag = LocalRAGPipeline()

# --------------------------------------------------
# User Input
# --------------------------------------------------

query = st.chat_input(
    "Enter your support question..."
)

# --------------------------------------------------
# Main Flow
# --------------------------------------------------

if query:

    st.session_state.history.append(
        {
            "role": "user",
            "message": query
        }
    )

    with st.chat_message("user"):
        st.write(query)

    with st.spinner("Analyzing Query..."):

        # ------------------------------------------
        # Persona Detection
        # ------------------------------------------

        persona_data = classify_persona(query)

        persona = persona_data.get(
            "persona",
            "Technical Expert"
        )

        persona_confidence = float(
            persona_data.get(
                "confidence",
                0.5
            )
        )

        persona_reason = persona_data.get(
            "reasoning",
            "No reasoning provided."
        )

        # ------------------------------------------
        # Retrieval
        # ------------------------------------------

        retrieved_docs = rag.retrieve_context(
            query,
            top_k=3
        )

        if retrieved_docs:

            best_score = max(
                item["score"]
                for item in retrieved_docs
            )

        else:

            best_score = 0.0

        escalation = should_escalate(
            query,
            best_score
        )

    # ------------------------------------------
    # Persona Details
    # ------------------------------------------

    left, right = st.columns([2, 1])

    with left:

        st.subheader(
            "Detected Persona"
        )

        st.success(persona)

        st.caption(
            f"Reason: {persona_reason}"
        )

        st.caption(
            f"Confidence: {persona_confidence:.2f}"
        )

    with right:

        st.subheader(
            "Retrieval Confidence"
        )

        st.metric(
            "Score",
            f"{best_score:.2f}"
        )

    st.divider()

    # ------------------------------------------
    # Sources
    # ------------------------------------------

    st.subheader(
        "Retrieved Sources"
    )

    source_names = []

    if retrieved_docs:

        for item in retrieved_docs:

            source = item["source"]

            source_names.append(source)

            with st.expander(source):

                st.write(
                    item["text"][:700]
                )

                st.caption(
                    f"Confidence: {item['score']:.2f}"
                )

    else:

        st.warning(
            "No relevant documents found."
        )

    st.divider()

    # ------------------------------------------
    # Generate Response
    # ------------------------------------------

    result = generate_adaptive_response(
        query,
        persona,
        retrieved_docs
    )

    if result["escalated"]:

        st.error(
            "Escalated To Human Support Agent"
        )

        st.subheader(
            "Human Handoff Summary"
        )

        st.json(
            result["handoff_summary"]
        )

    elif escalation:

        handoff = generate_handoff(
            persona,
            query,
            source_names,
            st.session_state.history
        )

        st.error(
            "Escalated To Human Support Agent"
        )

        st.subheader(
            "Human Handoff Summary"
        )

        st.json(handoff)

    else:

        response = result["response"]

        st.subheader(
            "Generated Response"
        )

        st.write(response)

        st.session_state.history.append(
            {
                "role": "assistant",
                "message": response
            }
        )

        with st.chat_message("assistant"):
            st.write(response)

    st.divider()