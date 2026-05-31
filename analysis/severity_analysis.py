import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pandas import DataFrame


def render(df: DataFrame):
    st.title("Dengue Grave e Sinais de Alarme")
    st.divider()
    dfc = df.dropna(subset=['DT_OBITO', 'DT_SIN_PRI']).copy()

    dfc["DT_OBITO"] = pd.to_datetime(dfc["DT_OBITO"], format="mixed")
    dfc["DT_SIN_PRI"] = pd.to_datetime(dfc["DT_SIN_PRI"], format="mixed")

    filtered = dfc[['DT_OBITO','DT_SIN_PRI']].copy()

    filtered["PRI_SINT_ATE_OBITO"] = filtered['DT_OBITO'] - filtered['DT_SIN_PRI']
    filtered["DIAS_ATE_OBITO"] = filtered["PRI_SINT_ATE_OBITO"].dt.days

    st.markdown("### Tempo entre o primeiro sintoma e o óbito")

    count = filtered["DIAS_ATE_OBITO"].value_counts().sort_index()

    st.bar_chart(count,  x_label="Dias até o óbito", y_label="Número de Pacientes")

    avg = filtered["DIAS_ATE_OBITO"].mean()
    st.markdown(" ### Tempo médio do primeiro sintoma até o óbito")
    st.text(f"{avg:.2f}")







