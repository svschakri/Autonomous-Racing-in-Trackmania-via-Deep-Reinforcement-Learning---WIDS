"""
P12 — Matplotlib pyplot fundamentals
Requires: pip install matplotlib numpy
Run: python 12_matplotlib_pyplot_fundamentals.py

This file introduces basic plotting with matplotlib.pyplot.
Each example opens a plot window. Close the window to continue.
"""

import matplotlib.pyplot as plt
import numpy as np


# 1. Your first plot
# pyplot provides simple functions for creating and displaying plots.
x = [1, 2, 3, 4, 5]
y = [2, 4, 3, 7, 6]

plt.plot(x, y)
plt.title("My First Plot")
plt.xlabel("X values")
plt.ylabel("Y values")
plt.show()


# 2. Line plots with markers and styling
# Markers show individual data points; linestyle changes the connecting line.
lap_numbers = [1, 2, 3, 4, 5]
lap_times = [62.4, 60.8, 61.5, 59.9, 58.7]

plt.plot(
    lap_numbers,
    lap_times,
    marker="o",
    linestyle="-",
    label="Lap time",
)
plt.title("Lap Time Across Attempts")
plt.xlabel("Lap number")
plt.ylabel("Time (seconds)")
plt.legend()
plt.grid(True)
plt.show()


# 3. Multiple lines on the same plot
# Each call to plot adds another data series to the current axes.
episodes = [1, 2, 3, 4, 5]
agent_a = [80, 85, 88, 91, 94]
agent_b = [75, 82, 84, 89, 90]

plt.plot(episodes, agent_a, marker="o", label="Agent A")
plt.plot(episodes, agent_b, marker="s", label="Agent B")
plt.title("Comparison Across Episodes")
plt.xlabel("Episode")
plt.ylabel("Score")
plt.legend()
plt.grid(True)
plt.show()


# 4. Bar charts
# Bar charts are useful for comparing separate categories.
controllers = ["Baseline", "Agent A", "Agent B"]
average_speeds = [42, 48, 51]

plt.bar(controllers, average_speeds)
plt.title("Average Speed by Controller")
plt.xlabel("Controller")
plt.ylabel("Average speed")
plt.show()


# 5. Scatter plots
# Scatter plots show the relationship between two numerical variables.
speeds = [30, 35, 40, 45, 50, 55]
lap_times = [72, 69, 66, 64, 61, 60]

plt.scatter(speeds, lap_times)
plt.title("Speed vs Lap Time")
plt.xlabel("Average speed")
plt.ylabel("Lap time (seconds)")
plt.grid(True)
plt.show()


# 6. Histograms
# A histogram groups numerical values into bins to show their distribution.
episode_times = [
    61, 59, 63, 60, 58, 62, 64, 60, 59, 61,
    57, 65, 62, 60, 58, 61, 63, 59, 60, 62,
]

plt.hist(episode_times, bins=6, edgecolor="black")
plt.title("Distribution of Episode Times")
plt.xlabel("Time (seconds)")
plt.ylabel("Number of episodes")
plt.show()


# 7. Subplots
# Subplots let us place multiple plots inside one figure.
x = np.arange(1, 6)
speed = np.array([30, 35, 40, 45, 50])
reward = np.array([10, 14, 19, 25, 32])

figure, axes = plt.subplots(1, 2, figsize=(10, 4))

axes[0].plot(x, speed, marker="o")
axes[0].set_title("Speed")
axes[0].set_xlabel("Episode")

axes[1].plot(x, reward, marker="s", color="orange")
axes[1].set_title("Reward")
axes[1].set_xlabel("Episode")

figure.suptitle("Training Metrics")
figure.tight_layout()
plt.show()


# 8. Saving a plot
# Save before calling show(), so the figure is saved as intended.
plt.plot(lap_numbers, lap_times, marker="o")
plt.title("Lap Time")
plt.xlabel("Lap number")
plt.ylabel("Time (seconds)")
plt.grid(True)
plt.savefig("lap_times.png", dpi=150, bbox_inches="tight")
plt.show()


# 9. Plotting NumPy data
# NumPy arrays can be passed directly to pyplot functions.
time_steps = np.arange(0, 10, 1)
observed_speed = np.array([0, 5, 12, 18, 23, 27, 30, 31, 31, 32])

plt.plot(time_steps, observed_speed, marker=".")
plt.title("Speed Over Time")
plt.xlabel("Time step")
plt.ylabel("Speed")
plt.grid(True)
plt.show()


# Quick self-check:
# A. Create a line plot showing a vehicle's speed over ten time steps.
# B. Add a title, axis labels, a legend and a grid to your plot.
# C. Create a bar chart comparing the scores of three agents.
# D. Use a scatter plot to show the relationship between speed and lap time.
# E. Create two subplots: one for speed and one for reward.
# F. Save one of your plots as a PNG image.
