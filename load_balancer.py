import random


def should_route() -> bool:
    number = random.randint(1, 100)
    return number < 50


if __name__ == "__main__":
    print(should_route())
