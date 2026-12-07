VALID_PLANTS = ["Tomato", "Lettuce", "Carrots"]
INVALID_PLANTS = ["Tomato", "lettuce", "Carrots"]


class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        Exception.__init__(self, message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        GardenError.__init__(self, message)


def water_plant(plant_name: str) -> None:
    if plant_name != plant_name.capitalize():
        msg = f"Invalid plant name to water: '{plant_name}'"
        raise PlantError(msg)
    print(f"Watering {plant_name}: [OK]")


def test_watering_system() -> None:
    print("Testing valid plants...")
    print("Opening watering system")
    try:
        for plant in VALID_PLANTS:
            water_plant(plant)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing watering system")

    print()

    print("Testing invalid plants...")

    print("Opening watering system")
    try:
        for plant in INVALID_PLANTS:
            water_plant(plant)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing watering system")


def main() -> None:
    print("=== Garden Watering System ===")
    print()

    test_watering_system()

    print()
    print("Cleanup always happens, even with errors!")


if __name__ == "__main__":
    main()
