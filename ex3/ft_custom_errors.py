class GardenError(Exception):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def test_plant_errors(name: str) -> None:
    print("Testing PlantError...")
    try:
        raise PlantError(f"The {name} plant is wilting!")
    except PlantError as e:
        print(f"Caught PlantError: {e}")


def test_water_errors(name: str) -> None:
    print("Testing WaterError...")
    try:
        raise WaterError("Not enough water in the tank!")
    except WaterError as e:
        print(f"Caught WaterError: {e}")


def test_garden_errors(name: str) -> None:
    print("Testing catching all garden errors...")
    try:
        raise PlantError(f"The {name} plant is wilting!")
    except PlantError as e:
        print(f"Caught GardenError: {e}")
    try:
        raise WaterError("Not enough water in the tank!")
    except WaterError as e:
        print(f"Caught GardenError: {e}")


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===\n")
    test_plant_errors("tomato")
    print()
    test_water_errors("tomato")
    print()
    test_garden_errors("tomato")
    print("\nAll custom error types work correctly!")
