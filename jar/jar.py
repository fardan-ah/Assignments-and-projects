class Jar:
    def __init__(self, capacity=12):
        if capacity < 0:
            raise ValueError("capacity should be a non-negative integer")
        # Initialize the capacity of the jar
        self.capacity = 12
        # Number of cookies
        self.cookies = 0


"""
    def __str__(self):
        ...

    def deposit(self, n):
        ...

    def withdraw(self, n):
        ...

    @property
    def capacity(self):
        ...

    @property
    def size(self):
        ...
"""