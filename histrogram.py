import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")

fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["salary"], bins=5, color="seagreen", edgecolor="black")
ax.set_title("Salary Distribution")
ax.set_xlabel("Salary")
ax.set_ylabel("Number of Employees")
plt.show()