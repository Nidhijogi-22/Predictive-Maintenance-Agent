import random


def get_sensor_data(machine_id: str):
    return {
        "machine_id": machine_id,
        "temperature": random.randint(60, 100),
        "vibration": random.randint(20, 90),
        "pressure": random.randint(30, 70),
        "running_hours": random.randint(100, 500),
    }
