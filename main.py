import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "corruption_index": [35, 40, 50, 60, 70],
    "economic_growth": [2.1, 2.5, 3.0, 3.4, 3.8]
})

print("Dataset:")
print(df)
print("\nSummary:")
print(df.describe())

plt.plot(df["corruption_index"], df["economic_growth"], marker="o")
plt.xlabel("Corruption Index")
plt.ylabel("Economic Growth")
plt.title("Corruption and Economic Growth")
plt.savefig("corruption_plot.png")

print("\nSaved plot as corruption_plot.png")