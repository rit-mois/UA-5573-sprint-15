from pathlib import Path

import pandas as pd
import plotly.graph_objects as go

project_dir = Path(__file__).resolve().parent.parent
input_dir = project_dir / "input"
image_dir = project_dir / "img"

red_wines = pd.read_csv(input_dir / "winequality-red.csv", sep=";")
white_wines = pd.read_csv(input_dir / "winequality-white.csv", sep=";")
all_wines = pd.concat([red_wines, white_wines], ignore_index=True)

wine_groups = {
    "Усі вина": all_wines,
    "Червоні": red_wines,
    "Білі": white_wines,
}

figure_width = 1050
figure_height = 980
top_margin = 115
bottom_margin = 145
header_center = 55

plot_height = figure_height - top_margin - bottom_margin
title_y = 1 - header_center / figure_height
dropdown_y = 1 + (top_margin - header_center) / plot_height

fig = go.Figure()
buttons = []
titles = []

for index, (label, wines) in enumerate(wine_groups.items()):
    correlations = wines.corr(method="pearson")
    row_count = f"{len(wines):,}".replace(",", " ")
    title = f"Кореляції характеристик вина — {label.lower()} (n={row_count})"
    titles.append(title)

    fig.add_trace(
        go.Heatmap(
            x=correlations.columns.tolist(),
            y=correlations.index.tolist(),
            z=correlations.to_numpy(),
            texttemplate="%{z:.2f}",
            hovertemplate="%{y} × %{x}<br>Кореляція: %{z:.3f}<extra></extra>",
            colorscale="RdBu_r",
            zmin=-1,
            zmax=1,
            colorbar=dict(title="Пірсон (r)"),
            visible=index == 0,
        )
    )

    buttons.append(
        dict(
            label=label,
            method="update",
            args=[
                {"visible": [group == label for group in wine_groups]},
                {"title.text": title},
            ],
        )
    )

fig.update_layout(
    width=figure_width,
    height=figure_height,
    margin=dict(l=170, r=100, t=top_margin, b=bottom_margin),
    title=dict(
        text=titles[0],
        x=0.04,
        xanchor="left",
        y=title_y,
        yanchor="middle",
        yref="container",
    ),
    updatemenus=[
        dict(
            type="dropdown",
            buttons=buttons,
            x=1,
            xanchor="right",
            y=dropdown_y,
            yanchor="middle",
        )
    ],
)

fig.update_xaxes(tickangle=-45)
fig.update_yaxes(autorange="reversed", scaleanchor="x", scaleratio=1)

image_dir.mkdir(exist_ok=True)
html_path = image_dir / "quality_correlations_interactive.html"
fig.write_html(html_path)

print(f"Графік збережено в {html_path}")
