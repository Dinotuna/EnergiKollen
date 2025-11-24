from dash import Dash, html, dcc
import pandas as pd
from dash.dependencies import Input, Output
import os

app = Dash(__name__)
app.title = "EnergiKollen"

CSV_PATH = "data/readings.csv"

app.layout = html.Div([
    html.Div([
        html.H1("EnergiKollen", style={"color": "blue"})
        ], style={"display": "flex", "alignItems": "center", "justifyContent": "space-between", "padding": "0px", "flex-direction": "column", "backgroundColor" : "lightblue"}),

    
    dcc.Interval(
        id="interval-component",
        interval=10 * 1000,   # refresh every 10 seconds
        n_intervals=0
    ),

    dcc.Graph(id="energy-chart"),
    
    dcc.Graph(id="energy-price"),

    html.Div([
        html.H1("Hej")
    ])
], style={"margin" : "0px"})


@app.callback(
    Output("energy-chart", "figure"),
    Input("interval-component", "n_intervals")
)
def update_chart(n):
    if not os.path.exists(CSV_PATH):
        return {"data": [], "layout": {"title": "Waiting for data..."}}

    df = pd.read_csv(CSV_PATH)

    return {
        "data": [
            {
                "x": df["timestamp"],
                "y": df["power_watts"],
                "type": "line",
                "name": "Förbrukning (W)"
            }
        ],
        "layout": {
            "title": "Live Effektförbrukning (W)"
        }
    }

# a = ["power_watts"] * 10


@app.callback(
    Output("energy-price", "figure"),
    Input("interval-component", "n_intervals")
)
def update_chart(n):
    if not os.path.exists(CSV_PATH):
        return {"data": [], "layout": {"title": "Waiting for data..."}}

    df = pd.read_csv(CSV_PATH)

    return {
        "data": [
            {
                "x": df["timestamp"],
                "y": df["power_watts"] *(1/360)*(1/1000)*1.37,
                "type": "line",
                "name": "Price paid (sek)"
            }
        ],
        "layout": {
            "title": "Live Effektförbrukning (W)"
        }
    }



if __name__ == "__main__":
    app.run(debug=True)
