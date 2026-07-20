import streamlit as st


SUGGESTED_QUESTIONS = [

    "Give me a summary.",

    "Which buildings are least efficient?",

    "Show abnormal energy usage.",

    "Which building consumes the most energy?",

    "How does outdoor temperature affect energy usage?",

    "Summarise the efficiency analysis."

]


def initialise_chat():

    if "messages" not in st.session_state:

        st.session_state.messages = []


def add_message(role, content):

    st.session_state.messages.append(

        {

            "role": role,

            "content": content

        }

    )


def render_chat():

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])


def show_assistant(agent_service):

    initialise_chat()

    st.header("🤖 Engineering AI Assistant")

    st.markdown(

        """
        Ask engineering questions about the building
        energy dataset.

        The AI uses an Agentic workflow consisting of

        Planner → Tools → Analysis → LLM

        It never performs calculations inside the LLM.
        """

    )

    st.divider()

    st.subheader("Example Questions")

    cols = st.columns(2)

    for i, question in enumerate(SUGGESTED_QUESTIONS):

        col = cols[i % 2]

        if col.button(

            question,

            use_container_width=True

        ):

            st.session_state.example_question = question

    st.divider()

    render_chat()

    question = st.chat_input(

        "Ask an engineering question..."

    )

    if question is None:

        question = st.session_state.pop(

            "example_question",

            None

        )

    if question:

        add_message(

            "user",

            question

        )

        with st.chat_message("user"):

            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner(

                "Analysing building data..."

            ):

                response = agent_service.ask(

                    question

                )

                answer = response["answer"]

                planner = response["planner_output"]

                st.markdown(answer)

                with st.expander(

                    "Analysis Used"

                ):

                    st.json(planner)

        add_message(

            "assistant",

            answer

        )

    st.divider()

    with st.expander(

        "About this Assistant",

        expanded=False

    ):

        st.markdown(

            """
            ### Agentic AI Architecture

            User Question

            ↓

            Planner Agent

            ↓

            Execution Engine

            ↓

            Tool Registry

            ↓

            Analysis Layer

            ↓

            Prompt Builder

            ↓

            LLM Groq

            ↓

            Engineering Report

             ───────────────────────────────

            Current Features

            ✔ Multi-Tool Planning

            ✔ Engineering Analytics

            ✔ Explainable AI Responses

            ✔ Streamlit Dashboard

            ✔ Modular Agentic AI Architecture

            ───────────────────────────────

            Future Roadmap

            • LangGraph Workflow Orchestration

            • Retrieval-Augmented Generation (RAG)

            • Vector Database Integration

            • Real-time Thermistor Sensor Analytics

            • Predictive Maintenance

            • Multi-Agent Collaboration

            ---

            The assistant explains structured
            engineering analysis rather than
            calculating answers itself.

            This reduces hallucinations and
            improves explainability.
            """

        )