MAX_PLANT_TEMP = 40
MIN_PLANT_TEMP = 0


def input_temperature(temp_str: str) -> int:
    temp_int = int(temp_str)
    if temp_int > MAX_PLANT_TEMP:
        msg = f"{temp_int}°C is too hot for plants (max {MAX_PLANT_TEMP}°C)"
        raise ValueError(msg)
    if temp_int < MIN_PLANT_TEMP:
        msg = f"{temp_int}°C is too cold for plants (min {MIN_PLANT_TEMP}°C)"
        raise ValueError(msg)
    return temp_int


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===")
    print()

    for temp_str in ["25", "abc", "100", "-50"]:
        print(f"Input data is '{temp_str}'")
        try:
            result = input_temperature(temp_str)
            print(f"Temperature is now {result}°C")
        except ValueError as e:
            print(f"Caught input_temperature error: {e}")
        print()

    print("All tests completed - program didn't crash!")


def main() -> None:
    test_temperature()


if __name__ == "__main__":
    main()
