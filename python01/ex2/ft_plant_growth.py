class Plant:
    def __init__(self, plant, height, days):
        self.plant = plant
        self.height = height
        self.days = days

    def show(self):
        print(f"{self.plant}: {self.height}cm, {self.days} days old")

    def grow(self):
        self.height = round(self.height + 0.8, 1)

    def age(self):
        self.days = self.days + 1


def week_of_growth(plant):
    begin = plant.height
    print("=== Garden Plant Growth ===")
    plant.show()
    for i in range(1, 8):
        plant.grow()
        plant.age()
        print(f"=== Day {i} ===")
        plant.show()
    print(f"Growth this week: {round(plant.height - begin, 1)}cm")


if __name__ == "__main__":
    rose = Plant("Rose", 25, 30)
    week_of_growth(rose)
