# Tipo de Cambio Peso-Dólar 

Dashboard interactivo que extrae, limpia, analiza y visualiza el histórico del tipo de cambio Peso-Dólar, usando datos en tiempo real del API SIE de Banco de México (Banxico).

## ¿Qué hace este proyecto?

- Extrae datos históricos del tipo de cambio directamente del API oficial de Banxico
- Limpia y estructura los datos con pandas (fechas, valores numéricos)
- Calcula variación diaria, promedio móvil de 30 días y volatilidad anual
- Identifica los días de mayor variación en el periodo
- Presenta todo en un dashboard interactivo con Streamlit

## Vista previa

[Dashboard preview](screenshot/dashboard.png)

## Tecnologías

- **Python** — lenguaje principal
- **pandas** — limpieza y análisis de datos
- **requests** — consumo del API de Banxico
- **plotly** — visualización interactiva
- **streamlit** — dashboard web

## Estructura del proyecto
banxico_tipo_cambio_tracker/
├── extraer_datos.py # Extrae y limpia los datos del API
├── analisis.py # Análisis exploratorio (variación, volatilidad)
├── app.py # Dashboard de Streamlit
├── datos/
│ └── historico.csv # Histórico guardado localmente
└── requirements.txt

## Demo
[Ver dashboard en vivo](https://banxico-tipo-cambio.streamlit.app)