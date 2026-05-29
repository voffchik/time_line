import random
import string

def random_string_10() -> str:
    """Return a random string of 10 ASCII letters and digits."""
    return ''.join(random.choices(string.ascii_letters + string.digits, k=10))

if __name__ == "__main__":
    print(random_string_10())
