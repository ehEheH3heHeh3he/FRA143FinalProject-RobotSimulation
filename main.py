from farm import Farm
from robot import HarvesterRobot, PlanterRobot, WatererRobot
from task import Task


def main() -> None:
    farm = Farm(width=10, height=5, charger_pos=(0, 0))

    # Robots: Planter, Waterer, and Harvester
    farm.add_robot(PlanterRobot(name="R1", pos=(0, 1), battery=25))
    farm.add_robot(PlanterRobot(name="R2", pos=(0, 2), battery=100))
    farm.add_robot(WatererRobot(name="R3", pos=(0, 3), battery=100))
    farm.add_robot(HarvesterRobot(name="R4", pos=(0, 4), battery=100))

    # Plot 1: Corn at (3, 1) -> PLANT -> WATER -> HARVEST
    farm.add_task(Task(name="Plant Corn #1", task_type="PLANT", pos=(3, 1), duration=2))
    farm.add_task(Task(name="Water Corn #1", task_type="WATER", pos=(3, 1), duration=2))
    farm.add_task(Task(name="Harvest Corn #1", task_type="HARVEST", pos=(3, 1), duration=2))

    # Plot 2: Rice at (6, 2) -> PLANT -> WATER -> HARVEST
    farm.add_task(Task(name="Plant Rice #2", task_type="PLANT", pos=(6, 2), duration=2))
    farm.add_task(Task(name="Water Rice #2", task_type="WATER", pos=(6, 2), duration=2))
    farm.add_task(Task(name="Harvest Rice #2", task_type="HARVEST", pos=(6, 2), duration=2))

    max_steps = 200
    while not farm.all_tasks_done() and farm.get_timestep() < max_steps:
        farm.step()

    farm.print_summary()


if __name__ == "__main__":
    main()