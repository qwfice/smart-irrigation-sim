# Smart Irrigation Simulation

## Project Overview
This project simulates a **smart irrigation robot** using Python and PyBullet.  
The robot autonomously moves between soil zones and waters areas where moisture is below a defined threshold.  
The simulation tracks moisture levels, water usage, and visualizes results over time.

This project is designed as a **high school research-level portfolio project**, demonstrating robotics, simulation, and basic environmental AI concepts.

---

## Research Summary
**Objective:**  
Investigate how an autonomous robot can maintain optimal soil moisture levels in multiple zones while minimizing water usage.

**Methodology:**  
- Simulated a robot in a 3D environment using PyBullet.  
- Defined four soil zones with dynamic moisture levels.  
- Implemented rule-based decision-making: water if moisture < 35.  
- Tracked water usage and moisture changes over 5 cycles.  
- Visualized results via color-coded zones and plotted moisture trends.

**Key Findings:**  
- Rule-based automation efficiently maintained moisture above the critical threshold.  
- Color-coded visualization clearly highlights areas requiring attention.  
- Logged data enables future development of AI-based optimization strategies.

**Potential Research Extensions:**  
- Apply reinforcement learning for optimal watering.  
- Scale to larger fields with more zones.  
- Simulate crop growth and health alongside moisture.

---

## Features
- **3D Simulation**: PyBullet GUI with a simple robot (R2D2 URDF) moving between soil zones.  
- **Soil Zones**: Four zones with dynamic moisture levels and visual indicators.  
- **Automatic Watering**: Robot waters zones below a threshold.  
- **Color-coded Moisture**: Soil zones change color based on moisture (red = dry, green = wet).  
- **Data Logging**: All actions and moisture levels are saved to `results.csv`.  
- **Graph Visualization**: Matplotlib plot showing moisture levels over cycles.

---

## File Structure


---

## Requirements
- Python 3.9+  
- PyBullet  
- Matplotlib  
- Pandas  

Install dependencies with:

```bash
pip install pybullet matplotlib pandas


You can run the code with
python main.py

