import pandas as pd
import streamlit as st


@st.cache_data
def load_data():

    train = pd.read_csv(
        "data/train_sample.csv"
    )

    weather = pd.read_csv(
        "data/weather_train.csv"
    )

    metadata = pd.read_csv(
        "data/building_metadata.csv"
    )

    return train, weather, metadata