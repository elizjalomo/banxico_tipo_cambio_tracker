import os
import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.environ["BANXICO_TOKEN"]
SERIE = "SF60653"

def obtener_datos(fecha_inicial, fecha_final):
    url = f"https://www.banxico.org.mx/SieAPIRest/service/v1/series/{SERIE}/datos/{fecha_inicial}/{fecha_final}"
    headers = {"Bmx-Token": TOKEN}
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()

datos = obtener_datos("2020-01-01", "2026-07-27")
df = pd.DataFrame(datos["bmx"]["series"][0]["datos"])
print(df.head())

df["fecha"] = pd.to_datetime(df["fecha"], format="%d/%m/%Y")
df["dato"] = pd.to_numeric(df["dato"], errors="coerce")

print(df.info())
print(df.head())

os.makedirs("datos", exist_ok=True)
df.to_csv("datos/historico.csv", index=False)
print("Datos guardados en datos/historico.csv")