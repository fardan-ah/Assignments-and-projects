class Jar:
    def __init__(self, capacity=12):

        # Capacity should be a non-nagetive integer
        self.capacity = capacity
        self.cookies_jar = []
        if capacity < 0 or len(self.cookies_jar) > self.capacity:
            raise ValueError
        else:
            self.cookies_jar = []

    # Return number of cookies present inside the cookie jar
    def __str__(self):
        return "🍪" * len(self.cookies_jar)

    def deposit(self, n):
        if n > self.cookies_jar:
            raise ValueError()
        else:
            for i in self.cookies_jar in range(n):
                i.append("🍪")