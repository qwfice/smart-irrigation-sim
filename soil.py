import random

class Soil:
    def __init__(self):
        self.zones = [
            {"name": "A", "pos": [2, 0], "moisture": random.randint(30, 60)},
            {"name": "B", "pos": [0, 2], "moisture": random.randint(30, 60)},
            {"name": "C", "pos": [-2, 0], "moisture": random.randint(30, 60)},
            {"name": "D", "pos": [0, -2], "moisture": random.randint(30, 60)},
        ]

    def evaporate(self):
        for zone in self.zones:
            zone["moisture"] -= random.randint(1, 3)

    def get_zones(self):
        return self.zones
