class Jar:
    def __init__(self, capacity=12):

        # Capacity should be a non-nagetive integer
        self.capacity = capacity
        self.cookies_jar = []
        if capacity < 0:
            raise ValueError("capacity should be a non-negative integer")

    # Return number of cookies present inside the cookie jar
    def __str__(self):
        self_cookies = self.cookies_jar.count("🍪")
        return "🍪" * self_cookies

    def deposit(self, n):

        # Number of cookies (to be added) should not exceed the capacity of the jar
        if n > self.capacity:
            raise ValueError("Exceeds the capacity of jar")
        else:
             # Append 'n' cookies to the jar
             self.cookies_jar.append("🍪" * n)

    def withdraw(self, n):
        if n