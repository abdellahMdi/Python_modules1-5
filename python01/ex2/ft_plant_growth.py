#from ex1.ft_garden_data import Plant

class Plant:
    def __init__(self, plant, height, age):
        self.plant = plant
        self.height = height
        self.age = age

    def show(self):
        print(f"{self.plant}: {self.height}cm, {self.age} days old")



def grow(self):
    self.height = self.height + 0.8


def age(self):
    self.age += 1


Plant.age = age
Plant.grow = grow


def week_of_growth(plant):
    begin = plant.height
    print("=== Garden Plant Growth ===")
    plant.show()
    for i in range(1, 8):
        plant.grow()
        plant.age()
        print("=== Day {days} ===")
        plant.show()
    print(f"Growth this week: {plant.height - begin}cm")


if __name__ == "__main__":
    rose = Plant("Rose", 25, 30)
    week_of_growth(rose)
