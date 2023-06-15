class Jar:
    def __init__(self, capacity=12):
        if capacity < 0:
            raise ValueError("capacity should be a non-negative integer")
        # Initialize the capacity of the jar
        self._capacity = capacity
        # Number of cookies
        self._cookies = 0

    def __str__(self):
        return self._cookies * "🍪"

    def deposit(self, n):
        if n > self._capacity:
            raise ValueError("Exceeds the capacity of the jar")
        self._cookies += n

    def withdraw(self, n):
        if n > self._cookies:
            raise ValueError("Can't withdraw that much cookies")
        self._cookies -= n

    @property
    def capacity(self):
        return self._capacity
    @property
    def size(self):
        return self._cookies

jar = Jar()
jar.deposit(5)
jar.withdraw(1)
print(jar)