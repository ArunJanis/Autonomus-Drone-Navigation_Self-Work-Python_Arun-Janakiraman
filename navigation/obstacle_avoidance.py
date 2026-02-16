def inject_dynamic_obstacle(city_map, position):
    x, y = position
    city_map[x][y] = 1  # convert free cell to obstacle
