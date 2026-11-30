import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(months, sales, marker="o", color="darkorange")
ax.set_title("Monthly Sales (Jan-Jun)")
ax.set_xlabel("Month")
ax.set_ylabel("Sales")
plt.show()