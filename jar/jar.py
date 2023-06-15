class Jar:
    def __init__(self, capacity=12):
        if capacity < 0:
            raise ValueError("capacity should be a non-negative integer")
        # Initialize the capacity of the jar
        self.capacity = 12
        # Number of cookies
        self.cookies = 0



    def __str__(self):
        return self.cookies * "🍪"

    def deposit(self, n):
        if n > self.capacity:
            raise ValueError("Exceeds the capacity of the jar")
        self.cookies += n
"""
    def withdraw(self, n):
        ...

    @property
    def capacity(self):
        ...

    @property
    def size(self):
        ...
"""
jar = Jar()
jar.deposit(5)
print(jar)