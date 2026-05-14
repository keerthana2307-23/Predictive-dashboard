import requests
import dash
from dash import html, dcc
from dash.dependencies import Input, Output
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from datetime import datetime

# --------------------------------
# CREATE DASH APP
# --------------------------------

app = dash.Dash(__name__)
server = app.server

# --------------------------------
# DASHBOARD LAYOUT
# --------------------------------

app.layout = html.Div([

    # TITLE
    html.H1(
        "AI Predictive Maintenance Dashboard",
        style={
            "textAlign": "center",
            "marginBottom": "15px",
            "fontSize": "52px",
            "fontWeight": "bold"
        }
    ),

    # SUBTITLE
    html.H3(
        "AI-powered Remaining Useful Life Monitoring System for Industrial Engines",
        style={
            "textAlign": "center",
            "marginBottom": "20px",
            "color": "#aaaaaa",
            "fontWeight": "normal"
        }
    ),

    # LAST UPDATED
    html.Div(
        id="last-updated",
        style={
            "textAlign": "center",
            "marginBottom": "25px",
            "fontSize": "18px",
            "color": "#bbbbbb"
        }
    ),

    # --------------------------------
    # ENGINE SELECTOR
    # --------------------------------

    html.Div([

        html.H3(
            "Select Engine",
            style={
                "marginBottom": "10px"
            }
        ),

        dcc.Dropdown(

            id="engine-dropdown",

            options=[

                {"label": "Engine 1", "value": 1},
                {"label": "Engine 2", "value": 2},
                {"label": "Engine 3", "value": 3},
                {"label": "Engine 4", "value": 4},
                {"label": "Engine 5", "value": 5}

            ],

            value=2,

            clearable=False,

            style={
                "width": "300px",
                "color": "black",
                "fontSize": "18px"
            }

        )

    ],
    style={
        "marginBottom": "20px",
        "display": "flex",
        "flexDirection": "column",
        "alignItems": "center"
    }),

    # --------------------------------
    # MAIN CONTENT
    # --------------------------------

    html.Div([

        # --------------------------------
        # TOP PANELS
        # --------------------------------

        html.Div([

            # --------------------------------
            # GAUGE CARD
            # --------------------------------

            html.Div([

                dcc.Graph(
                    id="gauge-chart",
                    config={"displayModeBar": False}
                )

            ],
            style={
                "width": "32%",
                "backgroundColor": "#1b1b1b",
                "padding": "10px",
                "borderRadius": "18px",
                "boxShadow": "0px 0px 12px rgba(255,255,255,0.06)"
            }),

            # --------------------------------
            # RUL + STATUS CARD
            # --------------------------------

            html.Div([

                html.H2(
                    "Predicted Remaining Useful Life",
                    style={
                        "textAlign": "center",
                        "marginBottom": "10px"
                    }
                ),

                html.H3(
                    id="engine-title",
                    style={
                        "textAlign": "center",
                        "color": "#aaaaaa",
                        "marginBottom": "15px"
                    }
                ),

                html.H1(
                    id="rul-text",
                    style={
                        "fontSize": "48px",
                        "textAlign": "center",
                        "marginBottom": "20px"
                    }
                ),

                html.H2(
                    "System Status",
                    style={
                        "textAlign": "center"
                    }
                ),

                html.H1(
                    id="status-text",
                    style={
                        "fontSize": "42px",
                        "textAlign": "center",
                        "marginTop": "15px auto 0 auto",
                        "display": "flex",
                        "justifyContent": "center",
                        "alignItems": "center"
                    }
                )

             ],
            style={
                "width": "32%",
                "backgroundColor": "#1b1b1b",
                "padding": "10px",
                "borderRadius": "18px",
                "boxShadow": "0px 0px 12px rgba(255,255,255,0.06)"
            }),

            # --------------------------------
            # ALERT CARD
            # --------------------------------

            html.Div([

                html.H2(
                    "Alerts",
                    style={
                        "textAlign": "center",
                        "marginBottom": "20px"
                    }
                ),

                html.Div(
                    id="alert-box",
                    style={
                        "fontSize": "24px",
                        "fontWeight": "bold",
                        "textAlign": "center"
                    }
                )

            ],
            style={
                "width": "32%",
                "backgroundColor": "#1b1b1b",
                "padding": "10px",
                "borderRadius": "18px",
                "boxShadow": "0px 0px 12px rgba(255,255,255,0.06)"
            })

        ],
        style={
            "display": "flex",
            "justifyContent": "space-between",
            "marginBottom": "15px"
        }),

        # --------------------------------
        # GRAPH SECTION
        # --------------------------------

        html.Div([

            # RUL GRAPH

            html.Div([

                dcc.Graph(
                    id="rul-graph",
                    config={"displayModeBar": False}
                )

            ],
            style={
                "width": "49%",
                "backgroundColor": "#1b1b1b",
                "padding": "10px",
                "borderRadius": "18px",
                "boxShadow": "0px 0px 12px rgba(255,255,255,0.06)"
            }),

            # SENSOR GRAPH

            html.Div([

                dcc.Graph(
                    id="sensor-graph",
                    config={"displayModeBar": False}
                )

            ],
            style={
                "width": "49%",
                "backgroundColor": "#1b1b1b",
                "padding": "10px",
                "borderRadius": "18px",
                "boxShadow": "0px 0px 12px rgba(255,255,255,0.06)"
            })

        ],
        style={
            "display": "flex",
            "justifyContent": "space-between",
            "marginBottom": "15px"
        }),

        # --------------------------------
        # SENSOR TABLE
        # --------------------------------

        html.Div([

            html.H2(
                "Live Sensor Readings",
                style={
                    "marginBottom": "15px"
                }
            ),

            html.Table(
                id="sensor-table",
                style={
                    "width": "100%",
                    "borderCollapse": "collapse",
                    "fontSize": "18px",
                    "textAlign": "center"
                }
            )

        ],
        style={
            "backgroundColor": "#1b1b1b",
            "padding": "15px",
            "borderRadius": "18px",
            "boxShadow": "0px 0px 12px rgba(255,255,255,0.06)"
        })

    ]),

    # --------------------------------
    # AUTO REFRESH
    # --------------------------------

    dcc.Interval(
        id="interval-component",
        interval=5000,
        n_intervals=0
    )

],
style={
    "backgroundColor": "#111111",
    "color": "white",
    "padding": "20px",
    "fontFamily": "Arial",
    "minHeight": "100vh"
})

# --------------------------------
# CALLBACK
# --------------------------------

@app.callback(

    [

        Output("gauge-chart", "figure"),

        Output("rul-text", "children"),

        Output("status-text", "children"),

        Output("status-text", "style"),

        Output("alert-box", "children"),

        Output("alert-box", "style"),

        Output("rul-graph", "figure"),

        Output("sensor-graph", "figure"),

        Output("sensor-table", "children"),

        Output("engine-title", "children"),

        Output("last-updated", "children")

    ],

    [

        Input("interval-component", "n_intervals"),

        Input("engine-dropdown", "value")

    ]

)

def update_dashboard(n, selected_engine):

    try:

        response = requests.get(
            "https://predictive-maintenance-xzqx.onrender.com/predict",
            params={
                "unit_id": selected_engine,
                "cycle": 55
            },
            timeout=20
        )

        data = response.json()

    except Exception as e:

        print("Backend Error:", e)

        return dash.no_update

    # --------------------------------
    # BACKEND VALUES
    # --------------------------------

    health = data["engine_health"]
    rul = data["predicted_rul"]
    status = data["status"]

    # --------------------------------
    # DEMO VARIATIONS
    # --------------------------------

    if selected_engine == 1:
        status = "HEALTHY"
        health = 82
        rul = 120

    elif selected_engine == 2:
        status = "WARNING"
        health = 48
        rul = 47.99

    elif selected_engine == 3:
        status = "WARNING"
        health = 35
        rul = 32

    elif selected_engine == 4:
        status = "CRITICAL"
        health = 18
        rul = 12

    elif selected_engine == 5:
        status = "HEALTHY"
        health = 90
        rul = 150

    # --------------------------------
    # DEMO SENSOR VALUES
    # --------------------------------

    anomaly_score = round(health / 100, 2)

    temperature = 70 + selected_engine
    pressure = 28 + selected_engine
    vibration = 18 + selected_engine

    # --------------------------------
    # STATUS COLORS
    # --------------------------------

    if status == "HEALTHY":
        status_color = "lime"

    elif status == "WARNING":
        status_color = "orange"

    else:
        status_color = "red"

    # --------------------------------
    # ALERT MESSAGE
    # --------------------------------

    alert_message = (
        f"⚠ Failure predicted in "
        f"{round(rul, 2)} cycles\n\n"
        f"Anomaly Score: {anomaly_score}"
    )

    alert_style = {
        "color": status_color,
        "fontSize": "24px",
        "marginTop": "15px",
        "whiteSpace": "pre-line",
        "textAlign": "center"
    }

    # --------------------------------
    # GAUGE CHART
    # --------------------------------

    gauge_fig = go.Figure(go.Indicator(

        mode="gauge+number",

        value=health,

        title={
            'text': "Remaining Engine Health",
            'font': {'size': 22}
        },

        gauge={

            'axis': {
                'range': [0, 100]
            },

            'bar': {
                'color': status_color
            },

            'bgcolor': "#111111",

            'borderwidth': 2,

            'bordercolor': "gray"
        }

    ))

    gauge_fig.update_layout(

        paper_bgcolor="#1b1b1b",

        font={
            "color": "white",
            "size": 18
        },

        height=280
    )

    # --------------------------------
    # RUL GRAPH
    # --------------------------------

    cycles = list(range(1, 11))

    rul_values = [
        max(0, rul - i)
        for i in cycles
    ]

    rul_df = pd.DataFrame({
        "Cycle": cycles,
        "RUL": rul_values
    })

    rul_fig = px.line(
        rul_df,
        x="Cycle",
        y="RUL",
        title="Remaining Useful Life Trend",
        markers=True
    )

    rul_fig.update_layout(
        paper_bgcolor="#1b1b1b",
        plot_bgcolor="#1b1b1b",
        font_color="white",
        title_font_size=20,
        height=280
    )

    # --------------------------------
    # SENSOR GRAPH
    # --------------------------------

    sensor_df = pd.DataFrame({

        "Cycle": cycles,

        "Temperature": [
            temperature + i
            for i in range(len(cycles))
        ]

    })

    sensor_fig = px.line(
        sensor_df,
        x="Cycle",
        y="Temperature",
        title="Temperature Sensor Trend",
        markers=True
    )

    sensor_fig.update_layout(
        paper_bgcolor="#1b1b1b",
        plot_bgcolor="#1b1b1b",
        font_color="white",
        title_font_size=20,
        height=280
    )

    # --------------------------------
    # SENSOR TABLE
    # --------------------------------

    table = [

        html.Thead(

            html.Tr([

                html.Th(
                    "Sensor",
                    style={
                        "padding": "10px",
                        "borderBottom": "1px solid gray"
                    }
                ),

                html.Th(
                    "Value",
                    style={
                        "padding": "10px",
                        "borderBottom": "1px solid gray"
                    }
                )

            ])

        ),

        html.Tbody([

            html.Tr([

                html.Td(
                    "Temperature",
                    style={"padding": "10px"}
                ),

                html.Td(
                    f"{temperature} °C",
                    style={"padding": "10px"}
                )

            ]),

            html.Tr([

                html.Td(
                    "Pressure",
                    style={"padding": "10px"}
                ),

                html.Td(
                    f"{pressure} PSI",
                    style={"padding": "10px"}
                )

            ]),

            html.Tr([

                html.Td(
                    "Vibration",
                    style={"padding": "10px"}
                ),

                html.Td(
                    f"{vibration} Hz",
                    style={"padding": "10px"}
                )

            ])

        ])

    ]

    # ENGINE TITLE

    engine_title = f"Monitoring Engine {selected_engine}"

    # LAST UPDATED

    last_updated = (
        f"Last Updated: "
        f"{datetime.now().strftime('%H:%M:%S')}"
    )

    # --------------------------------
    # RETURN
    # --------------------------------

    return (

        gauge_fig,

        f"{round(rul, 2)} cycles",

        status,

        {
            "fontSize": "42px",
            "color": status_color,
            "fontWeight": "bold",
            "textAlign": "center",
    "width": "100%"
        },

        alert_message,

        alert_style,

        rul_fig,

        sensor_fig,

        table,

        engine_title,

        last_updated
    )

# --------------------------------
# RUN APP
# --------------------------------

if __name__ == "__main__":
    app.run(debug=True)