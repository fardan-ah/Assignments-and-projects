class Jar:
    def __init__(self, capacity=12):

        # Capacity should be a non-nagetive integer
        if capacity < 0:
            raise ValueError
        else:
            cookie_jar = []