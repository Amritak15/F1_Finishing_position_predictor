import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.lines as mlines
import matplotlib.patches as mpatches


df = pd.read_csv("leclerc_2024.csv")
# Linear Regression


X = df[["GridPosition"]]
y = df["FinishPosition"]

model = LinearRegression()
model.fit(X, y)

x_line = np.linspace(
    df["GridPosition"].min(),
    df["GridPosition"].max(),
    100
).reshape(-1, 1)

y_line = model.predict(x_line)


# Scatter Plot


plt.figure(figsize=(8,6))

colors = []

for change in df["PositionChange"]:
    if change > 0:
        colors.append("green")
    elif change < 0:
        colors.append("red")
    else:
        colors.append("blue")

plt.scatter(
    df["GridPosition"],
    df["FinishPosition"],
    c=colors,
    s=80,
    alpha=0.8
)

plt.plot(
    x_line,
    y_line,
    color="black",
    linewidth=3
)

# Legend

gain = mpatches.Patch(color="green", label="Gained Positions")
same = mpatches.Patch(color="blue", label="No Position Change")
lost = mpatches.Patch(color="red", label="Lost Positions")
reg = mlines.Line2D([], [], color="black",
                    linewidth=3,
                    label="Regression Line")

plt.legend(
    handles=[gain, same, lost, reg],
    loc="upper left"
)

plt.xlabel("Grid Position")
plt.ylabel("Finish Position")
plt.title("Charles Leclerc (2024): Grid Position vs Finish Position")
plt.grid(True)

plt.tight_layout()

plt.savefig("scatter_plot.png", dpi=300)

plt.show()

# Histogram


plt.figure(figsize=(8,6))

plt.hist(
    df["PositionChange"],
    bins=7,
    color="skyblue",
    edgecolor="black"
)

plt.xlabel("Position Change")
plt.ylabel("Number of Races")
plt.title("Distribution of Position Changes")

plt.grid(True)

plt.savefig("histogram.png", dpi=300)

plt.show()