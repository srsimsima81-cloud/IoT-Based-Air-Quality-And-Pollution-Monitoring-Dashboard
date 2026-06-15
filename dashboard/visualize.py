import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../data/air_quality_log.csv")

plt.plot(df["AQI"])
plt.title("Air Quality Index Trend")
plt.xlabel("Time Step")
plt.ylabel("AQI Level")

plt.show()