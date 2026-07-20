import streamlit as st

# ==========================================================
# Configuration
# ==========================================================

from config import *

# ==========================================================
# Data Layer
# ==========================================================

from utils.data_loader import load_data
from utils.preprocessing import DataProcessor
from utils.features import engineer_features

# ==========================================================
# Analysis Layer
# ==========================================================

from analysis.metrics import BuildingMetrics
from analysis.efficiency import EfficiencyAnalyzer
from analysis.anomalies import AnomalyDetector
from analysis.summary import SummaryGenerator
from analysis.charts import Charts

# ==========================================================
# Agentic AI
# ==========================================================

from tools.tool_registry import ToolRegistry
from agents.agent_service import AgentService

# ==========================================================
# UI
# ==========================================================

from ui.overview import show_overview
from ui.analytics import show_analytics
from ui.assistant import show_assistant

# ==========================================================
# Streamlit Configuration
# ==========================================================

st.set_page_config(
    page_title="Thermal Agent AI",
    page_icon="🏠",
    layout="wide"
)

st.title("🏠 Thermal Agent AI")
st.caption("Agentic AI Platform for Building Energy Analysis")

# ==========================================================
# Load Dataset
# ==========================================================

@st.cache_data(show_spinner=False)
def prepare_dataset():

    train, weather, metadata = load_data()

    processor = DataProcessor(
        train,
        weather,
        metadata
    )

    processor.clean()

    df = processor.merge()

    df = engineer_features(df)

    return df


with st.spinner("Loading building dataset..."):

    full_df = prepare_dataset()

# ==========================================================
# Visualisation Sample
# ==========================================================

viz_df = full_df.sample(
    n=min(VISUALISATION_SAMPLE, len(full_df)),
    random_state=RANDOM_STATE
).copy()

# ==========================================================
# Analysis Objects
# ==========================================================

metrics = BuildingMetrics(full_df)

summary = SummaryGenerator(full_df)

efficiency = EfficiencyAnalyzer(full_df)

anomaly = AnomalyDetector(full_df)

charts = Charts(viz_df)

# ==========================================================
# Agentic AI
# ==========================================================

registry = ToolRegistry(full_df)

agent_service = AgentService(registry)

# ==========================================================
# Sidebar
# ==========================================================

st.sidebar.title("Thermal Agent AI")

st.sidebar.success("System Ready")

st.sidebar.markdown("---")

st.sidebar.metric(
    "Buildings",
    metrics.total_buildings()
)

st.sidebar.metric(
    "Rows Analysed",
    f"{len(full_df):,}"
)

st.sidebar.metric(
    "Visualisation Rows",
    f"{len(viz_df):,}"
)

st.sidebar.markdown("---")

st.sidebar.info(
    """
    Architecture

    ✓ Data Layer

    ✓ Analysis Layer

    ✓ Tool Layer

    ✓ Planner Agent

    ✓ LLM

    ✓ Streamlit UI
    """
)

# ==========================================================
# Tabs
# ==========================================================

tab1, tab2, tab3 = st.tabs(
    [
        "🏠 Overview",
        "📊 Analytics",
        "🤖 AI Assistant"
    ]
)

# ==========================================================
# Overview
# ==========================================================

with tab1:

    show_overview(
        metrics=metrics,
        summary=summary
    )

# ==========================================================
# Analytics
# ==========================================================

with tab2:

    show_analytics(
        charts=charts,
        efficiency=efficiency,
        anomaly=anomaly,
        viz_df=viz_df
    )

# ==========================================================
# AI Assistant
# ==========================================================

with tab3:

    show_assistant(
        agent_service
    )

# ==========================================================
# Footer
# ==========================================================

st.divider()

st.caption(
    "Thermal Agent AI | Agentic AI Engineering Demo | "
    "ASHRAE Great Energy Predictor III + Ollama + Streamlit"
)