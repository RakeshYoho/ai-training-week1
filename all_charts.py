import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

avg = df.groupby("department")["salary"].mean()
bars = axes[0, 0].bar(avg.index, avg.values, color="steelblue")
axes[0, 0].bar_label(bars, fmt="%.0f")
axes[0, 0].set_title("Average Salary per Department")

axes[0, 1].hist(df["salary"], bins=5, color="seagreen", edgecolor="black")
axes[0, 1].set_title("Salary Distribution")

for dept, group in df.groupby("department"):
    axes[1, 0].scatter(group["id"], group["salary"], label=dept)
axes[1, 0].set_title("ID vs Salary")
axes[1, 0].legend()

axes[1, 1].plot(months, sales, marker="o", color="darkorange")
axes[1, 1].set_title("Monthly Sales")

fig.tight_layout()
fig.savefig("all_charts.png", dpi=150)
plt.show()
