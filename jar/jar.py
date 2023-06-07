class Jar:

    """ Initialize a cookie jar """
    def __init__(self, capacity=12):

        # Capacity should be a non-nagetive integer
        self.capacity = capacity
        self.cookies_jar = ""
        if capacity < 0:
            raise ValueError("capacity should be a non-negative integer")

    """ Return number of cookies present inside the cookie jar """
    def __str__(self):
        self.cookies = self.cookies_jar.count("🍪")
        return "🍪" * self.cookies

    """ Add cookies to the jar """
    def deposit(self, n):

        # Number of cookies (to be added) should not exceed the capacity of the jar
        if n > self.capacity:
            raise ValueError("Exceeds the capacity of jar")
        else:
             self.cookies_jar.join("🍪" * n)

    """ Remove a specified number of cookies from the jar """
    def withdraw(self, n):
        if n > self.cookies:
            return ValueError("Number of cookies have to be removed is more than the cookies present!")
        else:
            self.cookies_jar.remove("🍪" * n)
