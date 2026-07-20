import streamlit as st


def show_analytics(
    charts,
    efficiency,
    anomaly,
    viz_df
):
    """
    Displays analytics dashboard.

    Parameters
    ----------
    charts : Charts
        Charts object

    efficiency : EfficiencyAnalyzer
        Efficiency analysis object

    anomaly : AnomalyDetector
        Anomaly detection object

    viz_df : DataFrame
        Sample dataframe for preview
    """

    st.header("📊 Building Energy Analytics")

    st.markdown(
        """
        Explore building energy consumption, weather trends,
        efficiency rankings and anomaly detection.
        """
    )

    # ==========================================================
    # DATA PREVIEW
    # ==========================================================

    with st.expander("Dataset Preview", expanded=False):

        st.dataframe(
            viz_df.head(50),
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    # ==========================================================
    # CHARTS
    # ==========================================================

    st.subheader("Energy Visualisations")

    col1, col2 = st.columns(2)

    with col1:

        st.plotly_chart(
            charts.energy_by_building_type(),
            use_container_width=True
        )

    with col2:

        st.plotly_chart(
            charts.temperature_distribution(),
            use_container_width=True
        )

    st.plotly_chart(
        charts.hourly_energy(),
        use_container_width=True
    )

    st.divider()

    # ==========================================================
    # EFFICIENCY
    # ==========================================================

    st.subheader("🏢 Least Efficient Buildings")

    efficiency_df = efficiency.building_efficiency()

    col1, col2 = st.columns([3, 1])

    with col1:

        st.dataframe(
            efficiency_df.head(20),
            use_container_width=True,
            hide_index=True
        )

    with col2:

        st.metric(
            "Buildings Ranked",
            len(efficiency_df)
        )

        st.metric(
            "Worst Building",
            int(efficiency_df.iloc[0]["building_id"])
        )

        st.metric(
            "Highest Energy/SqFt",
            round(
                efficiency_df.iloc[0]["energy_per_sqft"],
                3
            )
        )

    st.divider()

    # ==========================================================
    # ANOMALIES
    # ==========================================================

    st.subheader("⚠ High Energy Anomalies")

    anomaly_df = anomaly.detect_high_energy()

    col1, col2 = st.columns([3, 1])

    with col1:

        st.dataframe(
            anomaly_df.head(20),
            use_container_width=True,
            hide_index=True
        )

    with col2:

        st.metric(
            "Detected Events",
            len(anomaly_df)
        )

        if len(anomaly_df) > 0:

            st.metric(
                "Highest Reading",
                round(
                    anomaly_df["meter_reading"].max(),
                    2
                )
            )

            st.metric(
                "Average Reading",
                round(
                    anomaly_df["meter_reading"].mean(),
                    2
                )
            )

    st.divider()

    # ==========================================================
    # ENGINEERING OBSERVATIONS
    # ==========================================================

    st.subheader("Engineering Observations")

    observations = [

        "Buildings with the highest energy per square foot "
        "should be prioritised for investigation.",

        "Outdoor air temperature influences overall "
        "building energy demand.",

        "Energy anomalies may indicate abnormal operation, "
        "unexpected occupancy, or equipment faults.",

        "Building type strongly influences expected "
        "energy consumption patterns."

    ]

    for observation in observations:

        st.success(observation)

    st.divider()

    # ==========================================================
    # LIMITATIONS
    # ==========================================================

    with st.expander(
        "Analysis Limitations",
        expanded=False
    ):

        st.warning(
            """
            This analysis is based on building-level
            energy and weather data.

            The dataset does not contain:

            • Room-level thermistor measurements

            • Surface temperatures

            • Heat transfer coefficients

            • Thermal imaging

            • HVAC equipment telemetry

            Therefore, conclusions should be treated as
            building-level engineering insights rather
            than detailed thermal diagnostics.
            """
        )