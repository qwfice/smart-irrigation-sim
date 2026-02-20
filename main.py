import pybullet as p
import pybullet_data
import time

from robot import Robot
from soil import Soil

# Connect to PyBullet
p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.loadURDF("plane.urdf")

# Create objects
robot = Robot()
soil = Soil()

threshold = 35
total_water_used = 0

for step in range(5):  # simulation cycles
    print(f"\n--- Cycle {step + 1} ---")

    soil.evaporate()

    for zone in soil.get_zones():
        robot.move_to(zone["pos"])
        print(f"Zone {zone['name']} moisture: {zone['moisture']}")

        if zone["moisture"] < threshold:
            robot.water(zone)
            total_water_used += 10

    time.sleep(1)

print("\nSimulation Complete")
print("Water remaining:", robot.water_tank)
print("Total water used:", total_water_used)

time.sleep(5)
p.disconnect()
