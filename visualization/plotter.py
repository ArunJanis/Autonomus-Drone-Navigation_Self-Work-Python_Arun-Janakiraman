import matplotlib.pyplot as plt
import numpy as np


def animate_drone(city_map, path, start=None, goal=None, home=None):
    plt.figure(figsize=(6, 6))
    plt.imshow(city_map, cmap="gray_r")


    if goal:
        plt.scatter(goal[1], goal[0], color="Black", s=80, label="Mission Goal")


    # Plot static path
    x_path = [p[1] for p in path]
    y_path = [p[0] for p in path]
    plt.plot(x_path, y_path, color="Grey", linewidth=2, label="Planned Path")

    # Plot start & goal
    if start:
        plt.scatter(start[1], start[0], color="Green", s=80, label="Start")

    # Drone marker
    drone, = plt.plot([], [], "ro", markersize=5, label="Drone")

    plt.grid(True)
    plt.legend()
    plt.title("Autonomous Drone Navigation – Path Execution")
    plt.gca().invert_yaxis()

    # Animation loop
    for position in path:
        drone.set_data([position[1]], [position[0]])
        plt.pause(0.2)

    plt.show()
