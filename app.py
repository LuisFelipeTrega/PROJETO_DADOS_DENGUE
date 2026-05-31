import pandas as pd
import numpy as np
import re
import streamlit as st
import helpers
import analysis.severity_analysis

dengue_df = pd.read_csv("data/DENGBR_26.csv", low_memory=False)
ibge = pd.read_csv("data/municipios.csv", encoding="utf-8-sig")


ibge = helpers.normalize(ibge)

peek = ibge[:1000]


bar = st.sidebar


tab = bar.selectbox("Selecione a aba", ["Fatores de risco, gravidade e mortalidade"])



match tab:
   case "Fatores de risco, gravidade e mortalidade":
       analysis.severity_analysis.render(dengue_df)


