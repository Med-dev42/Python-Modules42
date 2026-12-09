def input_temperature(temp_str: str) -> int:
    print(f"Input data is '{temp_str}'")
    num = int(temp_str)
    if num > 40:
        raise ValueError(f"{num}°C is too hot for plants (max 40°C)")
    if num < 0:
        raise ValueError(f"{num}°C is too cold for plants (min 0°C)")
    return num


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===\n")
    for value in ("25", "abc", "100", "-50"):
        try:
            num = input_temperature(value)
            print(f"Temperature is now {num}°C")
        except ValueError as e:
            print(f"Caught input_temperature error: {e}")
        print("")
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
