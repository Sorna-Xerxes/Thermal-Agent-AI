import streamlit as st


def show_overview(metrics, summary):
    """
    Displays the project overview dashboard.

    Parameters
    ----------
    metrics : BuildingMetrics
        Metrics analysis object.

    summary : SummaryGenerator
        Summary analysis object.
    """

    st.header("🏠 Building Energy Overview")

    st.markdown(
        """
        Welcome to the **Thermal Agent AI Platform**.

        This application analyses building energy consumption using the
        ASHRAE Great Energy Predictor III dataset and provides engineering
        insights through an Agentic AI architecture.
        """
    )

    st.divider()

    # ---------------------------------------------------
    # KPI Cards
    # ---------------------------------------------------

    st.subheader("Key Performance Indicators")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="Buildings",
            value=f"{metrics.total_buildings():,}"
        )

    with col2:
        st.metric(
            label="Average Temperature (°C)",
            value=metrics.average_temperature()
        )

    with col3:
        st.metric(
            label="Average Energy",
            value=round(metrics.average_energy(), 2)
        )

    with col4:
        st.metric(
            label="Total Energy",
            value=f"{metrics.total_energy():,.0f}"
        )

    st.divider()

    # ---------------------------------------------------
    # Dataset Summary
    # ---------------------------------------------------

    st.subheader("Dataset Summary")

    summary_data = summary.generate()

    st.json(summary_data)

    st.divider()

    # ---------------------------------------------------
    # AI Pipeline
    # ---------------------------------------------------

    st.info(
        """
        The AI Assistant never reads raw CSV files directly.

        All engineering calculations are performed by specialised analysis
        modules. The Large Language Model receives only structured results,
        ensuring deterministic calculations and reducing hallucinations.
        """
    )

    st.divider()

    # ---------------------------------------------------
    # Dataset Information
    # ---------------------------------------------------

    with st.expander("Dataset Information", expanded=False):

        st.markdown(
            """
            **Dataset**

            - ASHRAE Great Energy Predictor III

            **Available Information**

            - Building metadata
            - Meter readings
            - Weather information
            - Outdoor air temperature
            - Cloud coverage
            - Wind speed
            - Building usage type
            - Floor area

            **Not Available**

            - Room-level thermistor sensors
            - Heat flux sensors
            - Wall insulation measurements
            - Thermal imaging
            - Occupancy sensors

            Therefore, engineering conclusions are based only on the
            available building-level energy and weather data.
            """
        )

    st.divider()

    # ---------------------------------------------------
    # Project Information
    # ---------------------------------------------------

    with st.expander("Project Architecture", expanded=False):

        st.markdown(
            """
            ### Software Architecture

            - Data Layer
            - Analysis Layer
            - Tool Layer
            - Planner Agent
            - LLM Layer
            - Streamlit Presentation Layer

            ### Technologies

            - Python
            - Pandas
            - Plotly
            - Streamlit
            - Ollama
            - Llama 3.1
            """
        )