import numpy as np
import base64

from dash import Dash, dcc, html
from dash.dependencies import Input, Output
import dash_bootstrap_components as dbc
import plotly.express as px

from rectangle_detection import *

#import pytesseract
#pytesseract.pytesseract.tesseract_cmd = r'C:\Users\vennt\AppData\Local\Programs\Tesseract-OCR\tesseract.exe'

external_stylesheets = ['https://codepen.io/chriddyp/pen/bWLwgP.css']

app = Dash(__name__, external_stylesheets=[
           external_stylesheets, dbc.themes.BOOTSTRAP])

app.layout = html.Div([
    html.Br(),
    dbc.Row([
        dbc.Col(
            html.Div([
                dcc.Upload(
                    id='upload-image',
                    children=html.Div([
                        'Drag and Drop or ',
                        html.A('Select Files')
                    ]),
                    style={
                        'width': '40%',
                        'height': '60px',
                        'lineHeight': '60px',
                        'borderWidth': '1px',
                        'borderStyle': 'dashed',
                        'borderRadius': '5px',
                        'textAlign': 'center',
                        'margin': '10px'
                    },
                    multiple=True
                ),
                html.Div(id='output-image-upload'),
            ]),
            width=5
        ),
        dbc.Col([
                html.H3('Change image styles'),
                html.Div([
                    html.Div(id='slider-output-container-h',
                             children="H lower and upper bounds"),
                    dcc.RangeSlider(0, 179, 1, value=[0, 179], id='h-range-slider', marks={
                                    0: "0", 179: "179"}, tooltip={'always_visible': True, 'placement': 'bottom'}),

                ]),

                html.Div([
                    html.Div(id='slider-output-container-s',
                             children="S lower and upper bounds"),
                    dcc.RangeSlider(0, 255, 1, value=[0, 50], id='s-range-slider', marks={
                                    0: "0", 255: "255"}, tooltip={'always_visible': True, 'placement': 'bottom'}),
                ]),
                html.Div([
                    html.Div(id='slider-output-container-v',
                             children="V lower and upper bounds"),
                    dcc.RangeSlider(0, 255, 1, value=[200, 255], id='v-range-slider', marks={
                                    0: "0", 255: "255"}, tooltip={'always_visible': True, 'placement': 'bottom'}),

                ]),

                html.Div([
                    html.Div(id='slider-output-container-canny',
                             children="Canny Edge Detection lower and upper threshold"),
                    dcc.RangeSlider(0, 500, 1, value=[30, 200], id='canny-range-slider', marks={
                                    0: "0", 500: "500"}, tooltip={'always_visible': True, 'placement': 'bottom'}),
                ]),
                html.Div([
                    html.Div(id='slider-output-container-peri',
                             children="Peri Edge Detection value"),
                    dcc.Slider(0, 0.3, value=0.018, id='peri-slider', 
                                     tooltip={'always_visible': True, 'placement': 'bottom'}),
                ]),
        ],
        width=5
        ),
    ], justify='center', style={'margin': 'auto'}),
    
    dbc.Row([
        dbc.Col([
            dcc.Graph(id='output-image-filtered'),
            ],
            style={
            'width': '25%',
            }
        ),
        dbc.Col([    
            dcc.Graph(id='bounding-box-plate'),
        ],
            style={
            'width': '25%',
            }
        ),
        dbc.Col([    
            dcc.Graph(id='detected-plate'),
        ],
            style={
            'width': '25%',
            }
        ),
    ])

])


@app.callback(Output('output-image-upload', 'children'),
              Input('upload-image', 'contents'))
def update_output(content):
    if content is not None:
        img = image_to_numpy(content)
        fig = px.imshow(img)
        return dcc.Graph(figure=fig, id='graph-image-upload')

@app.callback(
    Output('output-image-filtered', 'figure'),
    Output('bounding-box-plate', "figure"),
    Output('detected-plate', "figure"),
    Input("upload-image", "contents"),
    Input('h-range-slider', 'value'), Input('s-range-slider','value'), 
    Input('v-range-slider', 'value'), Input('canny-range-slider', 'value'),
    Input('peri-slider', 'value'),
)
def update_output(image, h, s, v, canny, peri_factor):
    return {}, {}, {}


if __name__ == '__main__':
    app.run_server(debug=True)