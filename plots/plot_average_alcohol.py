import json
from pathlib import Path

import matplotlib.pyplot as plt

project_dir = Path(__file__).resolve().parent.parent
output_dir = project_dir / "output"
image_dir = project_dir / "img"

alcohol_by_type = {}
for part_file in sorted((output_dir / "type_analysis").glob("part-*")):
    for line in part_file.read_text(encoding="utf-8").splitlines():
        wine_type, average = line.split(":")
        alcohol_by_type[wine_type.strip()] = float(average)

with (output_dir / "alcohol_by_quality.json").open(encoding="utf-8") as file:
    alcohol_by_quality = json.load(file)

type_values = [alcohol_by_type["red"], alcohol_by_type["white"]]
quality_values = [
    alcohol_by_quality["low_quality_avg_alcohol"],
    alcohol_by_quality["high_quality_avg_alcohol"],
]

fig, (type_ax, quality_ax) = plt.subplots(
    1, 2, figsize=(10, 5), sharey=True, layout="constrained"
)
fig.suptitle("Середній вміст алкоголю у вині")

type_bars = type_ax.bar(
    ["Червоні", "Білі"], type_values, color=["#993D56", "#D4B45F"]
)
type_ax.set_title("За типом вина")
type_ax.set_ylabel("Середній вміст алкоголю, %")
type_ax.bar_label(type_bars, fmt="%.2f%%", padding=4)

quality_bars = quality_ax.bar(
    ["Оцінка ≤ 4", "Оцінка ≥ 7"], quality_values, color=["#8BA6BC", "#427B79"]
)
quality_ax.set_title("За групою оцінки")
quality_ax.bar_label(quality_bars, fmt="%.2f%%", padding=4)

type_ax.set_ylim(0, max(type_values + quality_values) * 1.15)

image_dir.mkdir(exist_ok=True)
image_path = image_dir / "average_alcohol.png"
fig.savefig(image_path, dpi=150)
plt.close(fig)

print(f"Графік збережено в {image_path}")
