class Car3:
    color = None
    top_speed = None

    def get_info(self, x, y):
        self.color = x
        self.top_speed = y

        print(f"You have a {self.color} car with a top speed of {self.top_speed} km/h.")

    def calculate_average_speed(self, km, time):
        speed = km / time
        print(f"The average speed of car is {speed} km/h.")