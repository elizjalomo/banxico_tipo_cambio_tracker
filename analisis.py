import pandas as pd
import plotly.express as px

df = pd.read_csv("datos/historico.csv", parse_dates=["fecha"])

print(df["dato"].describe())
 
df["variacion"] = df["dato"].diff()
df["promedio_30d"] = df["dato"].rolling(window=30).mean()

print(df.tail(10))

top_variacion = df.reindex(df["variacion"].abs().sort_values(ascending=False).index).head(10)
print("Días con mayor variación:")
print(top_variacion[["fecha", "dato", "variacion"]])

df["año"] = df["fecha"].dt.year
resumen_anual = df.groupby("año")["dato"].agg(["mean", "min", "max", "std"])
print("\nResumen por año:")
print(resumen_anual)

fig = px.line(
    df,
    x="fecha",
    y=["dato", "promedio_30d"],
    title="Tipo de cambio Peso-Dolar y promedio movil 30 días",
    labels={"value": "Pesos por dolar", "fecha": "Fecha", "variable": "Serie"}
)
fig.show()
