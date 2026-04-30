import plotly.graph_objects as go
import plotly.express as px
import numpy as np


def criar_velocimetros(download, upload, ping):
    fig = go.Figure()

    specs = [
        ("Download", "Mbps", download, [0, 1000], [0.0, 0.32]),
        ("Upload",   "Mbps", upload,   [0, 1000], [0.34, 0.66]),
        ("Ping",     "ms",   ping,     [0, 200],  [0.68, 1.0]),
    ]

    for label, unit, value, axis_range, domain_x in specs:
        fig.add_trace(go.Indicator(
            mode="gauge+number",
            value=round(value, 1),
            title={"text": f"{label}<br><span style='font-size:0.8em'>{unit}</span>"},
            gauge={
                "axis": {"range": axis_range, "tickwidth": 1},
                "bar": {"color": "#1f77b4"},
                "bgcolor": "white",
                "borderwidth": 0,
            },
            domain={"x": domain_x, "y": [0.05, 1]},
        ))

    fig.update_layout(
        margin=dict(l=20, r=20, t=50, b=20),
        paper_bgcolor="rgba(0,0,0,0)",
        height=350,
    )
    return fig


def criar_grafico_historico(df):
    if df.empty:
        fig = go.Figure()
        fig.add_annotation(
            text="Sem dados para este mês",
            xref="paper", yref="paper",
            x=0.5, y=0.5,
            showarrow=False,
            font={"size": 18, "color": "#888888"},
        )
        fig.update_layout(
            xaxis={"visible": False},
            yaxis={"visible": False},
            paper_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=10, r=10, t=10, b=10),
        )
        return fig

    fig = px.line(
        df,
        x="data_hora",
        y=["download", "upload"],
        labels={"data_hora": "Data / Hora", "value": "Mbps", "variable": "Métrica"},
        color_discrete_map={"download": "#1f77b4", "upload": "#ff7f0e"},
    )
    fig.update_traces(mode="lines+markers", line={"width": 2}, marker={"size": 8})
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=10, b=10),
        legend={"title": ""},
        xaxis={"showgrid": False},
        yaxis={"gridcolor": "#eeeeee"},
    )
    return fig


def criar_mapa_calor(sinal_percentual):
    tamanho = 50
    centro = tamanho // 2

    gy, gx = np.ogrid[:tamanho, :tamanho]
    distancia = np.sqrt((gx - centro) ** 2 + (gy - centro) ** 2)
    distancia_max = np.sqrt(2) * centro

    matriz = sinal_percentual * (1 - distancia / distancia_max)
    matriz = np.clip(matriz, 0, 100)

    fig = go.Figure(go.Contour(
        z=matriz,
        colorscale="RdYlGn",
        showscale=True,
        colorbar=dict(title="Força do Sinal (%)"),
        contours={"coloring": "heatmap", "showlines": False},
        zmin=0,
        zmax=100,
    ))

    fig.update_layout(
        xaxis={"visible": False, "showgrid": False},
        yaxis={"visible": False, "showgrid": False, "scaleanchor": "x"},
        margin=dict(l=20, r=20, t=20, b=20),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=400,
    )
    return fig
