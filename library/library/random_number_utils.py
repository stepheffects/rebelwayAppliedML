import random

class RandomUtils:
    """
    Class for generation of random numbers
    """
    @staticmethod
    def generate_random_isbn() -> str:
        """
        Generate a random ID number of length 6 as a string
        """
        return "".join(random.choices(["978", "979"], k=1)) + "".join((random.choices(["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"], k=10)))