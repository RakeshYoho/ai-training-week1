import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")

fig, ax = plt.subplots(figsize=(8, 5))
for dept, group in df.groupby("department"):
    ax.scatter(group["id"], group["salary"], label=dept)
ax.set_title("Employee ID vs Salary")
ax.set_xlabel("Employee ID")
ax.set_ylabel("Salary")
ax.legend(title="Department")
plt.show()