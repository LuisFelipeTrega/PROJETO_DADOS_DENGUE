import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pandas import DataFrame

import helpers



def render(df: DataFrame):
    st.title("Dengue Grave e Sinais de Alarme")
    st.divider()

    __tempo_medio_obito__(df.copy())

    __taxa_de_letalidade__(df.copy())

    __idades__(df.copy())




def __tempo_medio_obito__(df : DataFrame):
    dfc = df.dropna(subset=['DT_OBITO', 'DT_SIN_PRI']).copy()

    dfc["DT_OBITO"] = pd.to_datetime(dfc["DT_OBITO"], format="mixed")
    dfc["DT_SIN_PRI"] = pd.to_datetime(dfc["DT_SIN_PRI"], format="mixed")

    filtered = dfc[['DT_OBITO','DT_SIN_PRI']].copy()

    filtered["PRI_SINT_ATE_OBITO"] = filtered['DT_OBITO'] - filtered['DT_SIN_PRI']
    filtered["DIAS_ATE_OBITO"] = filtered["PRI_SINT_ATE_OBITO"].dt.days

    st.subheader("Tempo entre o primeiro sintoma e o óbito")

    count = filtered["DIAS_ATE_OBITO"].value_counts().sort_index()

    st.bar_chart(count,  x_label="Dias até o óbito", y_label="Número de Pacientes")

    avg = filtered["DIAS_ATE_OBITO"].mean()

    st.metric("Tempo médio do primeiro sintoma até o óbito", f"{avg:.2f}")

def __taxa_de_letalidade__(df : DataFrame):
    infectados = len(df)
    obitos = df[df["DT_OBITO"].notna()]["DT_OBITO"].count()

    letalidade = (obitos / infectados) * 100

    st.metric("Taxa de letalidade", f"{letalidade:.3f}")




def __idades__(df: DataFrame):

   df = helpers.idade_real(df)

   count = df["IDADE_REAL"].value_counts().sort_index()

   st.bar_chart(count, x_label="Idade", y_label="Quantidade de casos")




