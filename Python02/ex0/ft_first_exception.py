def input_temperature(temp_str: str) -> int:
    print(f"Input data is '{temp_str}'")
    return int(temp_str)


def test_temperature() -> None:
    print("=== Garden Temperature ===\n")
    try:
        num = input_temperature("25")
        print(f"Temperature is now {num}°C")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")
    print("")
    try:
        num = input_temperature("abc")
        print(f"Temperature is now {num}°C")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")
    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
