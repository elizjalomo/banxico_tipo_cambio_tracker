# Tipo de Cambio Peso-Dólar (Banxico)

Dashboard interactivo que extrae, analiza y visualiza el tipo de cambio Peso-Dólar usando el API SIE de Banco de México.

## Cómo correrlo
1. `pip install -r requirements.txt`
2. Crear un archivo `.env` con `BANXICO_TOKEN=tu_token`
3. `python extraer_datos.py`
4. `streamlit run app.py`