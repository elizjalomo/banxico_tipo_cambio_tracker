import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Tipo de Cambio Peso-Dólar", layout="wide")

st.title("Tipo de Cambio Peso-Dólar (Banxico)")
st.caption("Datos del API SIE de Banco de México — serie SF60653")
df = pd.read_csv("datos/historico.csv", parse_dates=["fecha"])
df["variacion"] = df["dato"].diff()
df["promedio_30d"] = df["dato"].rolling(window=30).mean()

fecha_min = df["fecha"].min().date()
fecha_max = df["fecha"].max().date()

rango = st.date_input(
    "Selecciona un rango de fechas",
    value=(fecha_min, fecha_max),
    min_value=fecha_min,
    max_value=fecha_max
)

if len(rango) == 2:
    inicio, fin = rango
    df_filtrado = df[(df["fecha"].dt.date >= inicio) & (df["fecha"].dt.date <= fin)]
else:
    df_filtrado = df

col1, col2, col3 = st.columns(3)
col1.metric("Último valor", f"${df_filtrado['dato'].iloc[-1]:.4f}")
col2.metric("Máximo en el rango", f"${df_filtrado['dato'].max():.4f}")
col3.metric("Mínimo en el rango", f"${df_filtrado['dato'].min():.4f}")

# Grafica
fig = px.line(
    df_filtrado,
    x="fecha",
    y=["dato", "promedio_30d"],
    title="Tipo de cambio y promedio móvil 30 días",
    labels={"value": "Pesos por dólar", "fecha": "Fecha", "variable": "Serie"}
)
st.plotly_chart(fig, use_container_width=True)

st.subheader("Días con mayor variación")
top_variacion = df_filtrado.reindex(
    df_filtrado["variacion"].abs().sort_values(ascending=False).index
).head(10)
st.dataframe(
    top_variacion[["fecha", "dato", "variacion"]].reset_index(drop=True),
    use_container_width=True
)