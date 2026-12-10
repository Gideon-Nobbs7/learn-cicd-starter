import random

def correct(x: int) -> int:
    random_number = random.randint(1, 1_000)
    return random_number * x

if __name__ == "__main__":
    ans = correct(4)
    print(ans)