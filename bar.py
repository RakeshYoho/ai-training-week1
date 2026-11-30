import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")
avg = df.groupby("department")["salary"].mean()

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(avg.index, avg.values, color="steelblue")
ax.bar_label(bars, fmt="%.0f")
ax.set_title("Average Salary per Department")
ax.set_xlabel("Department")
ax.set_ylabel("Average Salary")
plt.show()