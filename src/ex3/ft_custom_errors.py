MIN_WATER_LEVEL = 10


class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        Exception.__init__(self, message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        GardenError.__init__(self, message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        GardenError.__init__(self, message)


def check_plant(*, plant_name: str, is_wilting: bool) -> None:
    if is_wilting:
        msg = f"The {plant_name} plant is wilting!"
        raise PlantError(msg)


def check_water(water_level: int) -> None:
    if water_level < MIN_WATER_LEVEL:
        msg = "Not enough water in the tank!"
        raise WaterError(msg)


def test_custom_errors() -> None:
    print("=== Custom Garden Errors Demo ===")
    print()

    print("Testing PlantError...")
    try:
        check_plant(plant_name="tomato", is_wilting=True)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
    print()

    print("Testing WaterError...")
    try:
        check_water(2)
    except WaterError as e:
        print(f"Caught WaterError: {e}")
    print()

    print("Testing catching all garden errors...")
    try:
        check_plant(plant_name="tomato", is_wilting=True)
    except GardenError as e:
        print(f"Caught GardenError: {e}")
    try:
        check_water(2)
    except GardenError as e:
        print(f"Caught GardenError: {e}")

    print()
    print("All custom error types work correctly!")


def main() -> None:
    test_custom_errors()


if __name__ == "__main__":
    main()
