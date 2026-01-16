import random


def should_route_to_primary() -> bool:
    number = random.randint(1, 100)
    return number < 50


if __name__ == "__main__":
    print(should_route_to_primary())
