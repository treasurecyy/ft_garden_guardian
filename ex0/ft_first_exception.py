def input_temperature(temp: str) -> int:
    return int(temp)


def test_temperature(temp: str) -> None:
    try:
        temperature = input_temperature(temp)
        print(f"Input data is '{temp}'")
        print(f"Temperature is now {temperature}°C")
    except ValueError as e:
        print(f"Input data is '{temp}'")
        print(f"Caught input_temperature error: {e}")


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    print()
    test_temperature("25")
    print()
    test_temperature("abc")
    print("\nAll tests completed - program didn't crash!")
