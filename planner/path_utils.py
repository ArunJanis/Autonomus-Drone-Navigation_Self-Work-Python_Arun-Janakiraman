def is_path_blocked(city_map, path):
    """
    Returns True if any cell in the remaining path is now an obstacle
    """
    for (x, y) in path:
        if city_map[x][y] == 1:
            return True
    return False
