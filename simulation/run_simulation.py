from map.city_map import create_city_map
from planner.astar import AStarPlanner
from planner.path_utils import is_path_blocked
from navigation.drone import Drone
from navigation.obstacle_avoidance import inject_dynamic_obstacle
from navigation.rth import trigger_rth
from visualization.plotter import animate_drone

# ------------------ Setup ------------------
city_map = create_city_map()

start = (0, 0)
goal = (4, 9)

drone = Drone(start=start, battery=100)
planner = AStarPlanner(city_map)

path = planner.find_path(start, goal)
if path is None:
    raise RuntimeError("No initial path found")

executed_path = []

dynamic_obstacle_step = 4
obstacle_offset = 2
dynamic_obstacle_position = path[min(dynamic_obstacle_step + obstacle_offset, len(path) - 1)]

print("Mission started")

# ------------------ Mission Loop ------------------
step_index = 0
while step_index < len(path):
    position = path[step_index]
    executed_path.append(position)
    drone.move(position)

    print(f" Position: {drone.position},  Battery: {drone.battery}, Mode: {drone.mode}")

    # --- Battery check (highest priority) ---
    if drone.battery_low():
        trigger_rth(drone)
        planner = AStarPlanner(city_map)
        rth_path = planner.find_path(drone.position, drone.home)

        if rth_path:
            executed_path.extend(rth_path[1:])
        else:
            print("No safe RTH path found")

        break

    # --- Dynamic obstacle injection ---
    if step_index == dynamic_obstacle_step:
        print("Dynamic obstacle appeared at:", dynamic_obstacle_position)
        inject_dynamic_obstacle(city_map, dynamic_obstacle_position)

        remaining_path = path[step_index + 1:]
        if is_path_blocked(city_map, remaining_path):
            print("Path blocked! Replanning...")
            planner = AStarPlanner(city_map)
            replanned = planner.find_path(drone.position, goal)

            if replanned:
                path = executed_path + replanned[1:]
                step_index = len(executed_path) - 1  # reset index safely
                print("Replanned successfully")
            else:
                print("Replanning failed")
                break

    step_index += 1

print("Mission complete")

# ------------------ Visualize ------------------
animate_drone(
    city_map,
    executed_path,
    start=start,
    goal=goal,
    home=drone.home
)
