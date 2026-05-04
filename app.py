import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="EDA App", layout="wide")

st.title("📊 Análisis Exploratorio de Datos (EDA)")

# Subir archivo
archivo = st.file_uploader("Sube tu archivo CSV", type=["csv"])

if archivo is not None:
    df = pd.read_csv(archivo)

    st.success("✅ Archivo cargado correctamente")

    # Mostrar primeras filas
    st.subheader("🔍 Vista previa (head)")
    st.dataframe(df.head())

    # Información general
    st.subheader("📌 Información del dataset")
    st.write(df.info())

    # Estadísticas descriptivas
    st.subheader("📈 Estadísticas descriptivas")
    st.dataframe(df.describe())

    # Valores nulos
    st.subheader("❗ Valores nulos")
    st.write(df.isnull().sum())

    # Selección de columnas numéricas
    columnas_numericas = df.select_dtypes(include=['int64', 'float64']).columns

    if len(columnas_numericas) > 0:
        st.subheader("📊 Histogramas")

        columna = st.selectbox("Selecciona una columna", columnas_numericas)

        fig, ax = plt.subplots()
        df[columna].hist(ax=ax)
        st.pyplot(fig)

    # Correlación
    if len(columnas_numericas) > 1:
        st.subheader("🔥 Matriz de correlación")
        st.dataframe(df[columnas_numericas].corr())

else:
    st.warning("⚠️ Sube un archivo CSV para comenzar")
