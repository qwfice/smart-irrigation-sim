import pybullet as p
import pybullet_data
import time

class Robot:
    def __init__(self):
        p.setAdditionalSearchPath(pybullet_data.getDataPath())
        self.robot_id = p.loadURDF("r2d2.urdf", [0, 0, 0.1])
        self.water_tank = 100  # total water available

    def move_to(self, position):
        x, y = position
        p.resetBasePositionAndOrientation(
            self.robot_id,
            [x, y, 0.1],
            [0, 0, 0, 1]
        )
        time.sleep(1)

    def water(self, zone):
        if self.water_tank > 0:
            print(f"Watering zone {zone['name']}")
            zone["moisture"] += 20
            self.water_tank -= 10
        else:
            print("Water tank empty!")
