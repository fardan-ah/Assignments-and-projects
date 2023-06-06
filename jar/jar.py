class Jar:
    def __init__(self, capacity=12):

        # Capacity should be a non-nagetive integer
        if capacity < 0:
            raise ValueError
        else:
            self.cookies_jar = []

    # Return number of cookies present inside the cookie jar
    def __str__(self)
        return "🍪" * len(self.cookies_jar)

    def deposit(self, n):
        