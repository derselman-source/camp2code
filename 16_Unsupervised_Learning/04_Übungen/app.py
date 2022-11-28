import dash
from dash import dcc
from dash import html
from dash.dependencies import Input, Output, State
import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
import plotly.graph_objs as go
import joblib
from sklearn.preprocessing import StandardScaler
import numpy as np


# Laden des Modells und standardisieren












app = dash.Dash(
    __name__,
    external_stylesheets=[dbc.themes.FLATLY],
    meta_tags=[
        {"name": "viewport"},
        {"content": "width = device,width, initial-scale=1.0"},
    ],
)

app.layout = html.Div(
    [
        html.H1("Enter new values"),
        html.Div(
            [
                html.Div(
                    [
                        html.Label("sensor_value_00: "),
                        dcc.Input(
                            id="sensor_value_00",
                            type="number",
                            style={"margin-left": "10px"},
                        ),
                    ],
                    className="col-3",
                ),
                html.Div(
                    [
                        html.Label("sensor_value_01: "),
                        dcc.Input(
                            id="sensor_value_01",
                            type="number",
                            style={"margin-left": "10px"},
                        ),
                    ],
                    className="col-3",
                ),
                html.Div(
                    [
                        html.Label("sensor_value_02: "),
                        dcc.Input(
                            id="sensor_value_02",
                            type="number",
                            style={"margin-left": "10px"},
                        ),
                    ],
                    className="col-3",
                ),
                html.Div(
                    [
                        html.Label("sensor_value_03: "),
                        dcc.Input(
                            id="sensor_value_03",
                            type="number",
                            style={"margin-left": "10px"},
                        ),
                    ],
                    className="col-3",
                ),
                html.Div(
                    [
                        html.Label("sensor_value_04: "),
                        dcc.Input(
                            id="sensor_value_04",
                            type="number",
                            style={"margin-left": "10px"},
                        ),
                    ],
                    className="col-3",
                ),
            ]
        ),
        html.Button(
            "Submit",
            id="submit-button",
            style={
                "font-size": "12px",
                "width": "140px",
                "display": "inline-block",
                "margin-bottom": "10px",
                "margin-top": "10px",
                "margin-right": "5px",
                "height": "30px",
                "verticalAlign": "top",
            },
        ),
        html.Div(id="output-state"),
        dcc.Graph(id="output-graph"),
        dcc.Store(id="kmeans-value", storage_type="memory"),
    ],
    className="container",
    style={
        "max-width": "80vw",
        "paddingTop": "50px",
        "paddingBottom": "50px",
    },
)


@app.callback(
    Output("output-state", "children"),
    Output("kmeans-value", "data"),
    [Input("submit-button", "n_clicks")],
    [
        State("sensor_value_00", "value"),
        State("sensor_value_01", "value"),
        State("sensor_value_02", "value"),
        State("sensor_value_03", "value"),
        State("sensor_value_04", "value"),
    ],
)
def update_output_text(
    n_clicks,
    sensor_value_00,
    sensor_value_01,
    sensor_value_02,
    sensor_value_03,
    sensor_value_04,
):
    pass


@app.callback(
    Output("output-graph", "figure"),
    [Input("submit-button", "n_clicks"), Input("kmeans-value", "data")],
    [
        State("sensor_value_00", "value"),
        State("sensor_value_01", "value"),
        State("sensor_value_02", "value"),
        State("sensor_value_03", "value"),
        State("sensor_value_04", "value"),
    ],
)
def return_figure(
    n_clicks,
    kmeans_class,
    sensor_value_00,
    sensor_value_01,
    sensor_value_02,
    sensor_value_03,
    sensor_value_04,
):
    pass


if __name__ == "__main__":
    app.run_server(debug=True)
