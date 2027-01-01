from pathlib import Path

import pandas as pd
import plotly.graph_objects as go

project_dir = Path(__file__).resolve().parent.parent
input_dir = project_dir / "input"
image_dir = project_dir / "img"

red_wines = pd.read_csv(input_dir / "winequality-red.csv", sep=";")
white_wines = pd.read_csv(input_dir / "winequality-white.csv", sep=";")

qualities = sorted(set(red_wines["quality"]) | set(white_wines["quality"]))

fig = go.Figure()

wine_groups = [
    ("Червоні", red_wines, "#993D56"),
    ("Білі", white_wines, "#D4B45F"),
]

for label, wines, color in wine_groups:
    counts = wines["quality"].value_counts().reindex(qualities, fill_value=0)

    fig.add_bar(
        name=label,
        x=qualities,
        y=counts.tolist(),
        marker_color=color,
        hovertemplate="Оцінка %{x}<br>Кількість вин: %{y}<extra>%{fullData.name}</extra>",
    )

fig.update_layout(
    title="Розподіл оцінок червоних і білих вин",
    barmode="group",
    xaxis=dict(title="Оцінка якості", tickmode="array", tickvals=qualities),
    yaxis=dict(title="Кількість вин", rangemode="tozero"),
)

image_dir.mkdir(exist_ok=True)
html_path = image_dir / "quality_distribution_interactive.html"
fig.write_html(html_path)

print(f"Графік збережено в {html_path}")
