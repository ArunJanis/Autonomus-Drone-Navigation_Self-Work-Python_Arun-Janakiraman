class Drone:
    def __init__(self, start, battery=100):
        self.position = start
        self.home = start
        self.battery = battery
        self.mode = "MISSION"  # MISSION or RTH

    def move(self, next_position):
        self.position = next_position
        self.battery -= 1

    def battery_low(self, threshold=20):
        return self.battery <= threshold
