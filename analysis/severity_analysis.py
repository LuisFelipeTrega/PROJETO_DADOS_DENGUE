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

    __hospitalizacoes__(df.copy())

    __tempo_hospitalizacoes__(df.copy())



def __tempo_medio_obito__(df : DataFrame):

    st.title("Óbitos")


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

    st.metric("Taxa de letalidade", f"{letalidade*100:.2f}%")




def __idades__(df: DataFrame):
    st.title("Idades")

    df = helpers.idade_real(df)

    count = df["IDADE_REAL"].value_counts().sort_index()

    st.bar_chart(count, x_label="Idade", y_label="Quantidade de casos")

    df = df[df["DT_OBITO"].notna()]

    count_obitos = df["IDADE_REAL"].value_counts().sort_index()

    st.subheader("Óbito por idade")

    st.bar_chart(count_obitos, x_label="Idade", y_label="Quantidade de óbitos")

    total_obitos = len(df)

    st.metric("Total de óbitos", total_obitos)


def __hospitalizacoes__(df: DataFrame):

    st.title("Hospitalizações")

    hospitalizados = df[df["HOSPITALIZ"] == 1]


    total = len(df)

    quant = len(hospitalizados)

    porc = (quant / total) * 100

    st.metric("Porcentagem de hospitalizações confirmadas", f"{porc:.2f}%")

    st.metric("Número total de hospitalizações", f"{quant}")


def __tempo_hospitalizacoes__(df: DataFrame):

    st.title("Tempo de hospitalização")

    dfc = df.dropna(subset=['DT_INTERNA', 'DT_ENCERRA']).copy()

    dfc["DT_INTERNA"] = pd.to_datetime(dfc["DT_INTERNA"], format="mixed")
    dfc["DT_ENCERRA"] = pd.to_datetime(dfc["DT_ENCERRA"], format="mixed")

    filtered = dfc[['DT_INTERNA','DT_ENCERRA']].copy()

    filtered["INT_ATE_ENC"] =  filtered['DT_ENCERRA'] - filtered['DT_INTERNA']
    filtered["DIAS_ATE_ENC"] = filtered["INT_ATE_ENC"].dt.days

    clean = filtered[(filtered["DIAS_ATE_ENC"] >= 0) & (filtered["DIAS_ATE_ENC"] < 120)]

    count = clean["DIAS_ATE_ENC"].value_counts().sort_index()

    st.bar_chart(count, x_label="Dias até encerramento após hospitalização", y_label="Casos")

    media = clean["DIAS_ATE_ENC"].mean()

    st.metric("Média de dias até encerramento", f"{media:.2f}")