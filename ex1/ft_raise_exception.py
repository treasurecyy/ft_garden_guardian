def input_temperature(temp: str) -> int:
    temperature = int(temp)
    if 0 <= temperature <= 40:
        return temperature
    elif temperature > 40:
        raise Exception(f"{temperature}°C is too hot for plants (max 40°C)")
    else:
        raise Exception(f"{temperature}°C is too cold for plants (min 0°C)")


def test_temperature(temp: str) -> None:
    try:
        temperature = input_temperature(temp)
        print(f"Input data is '{temp}'")
        print(f"Temperature is now {temperature}°C")
    except ValueError as e:
        print(f"Input data is '{temp}'")
        print(f"Caught input_temperature error: {e}")
    except Exception as e:
        print(f"Input data is '{temp}'")
        print(f"Caught input_temperature error: {e}")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===")
    print()
    test_temperature("25")
    print()
    test_temperature("abc")
    print()
    test_temperature("100")
    print()
    test_temperature("-50")
    print("\nAll tests completed - program didn't crash!")
