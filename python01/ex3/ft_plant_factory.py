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


def create_plants(plants):
    elements = []
    print("=== Plant Factory Output ===")
    for i in range(0, len(plants)):
        print("Created:", end="")
        elements.append(Plant(plants[i]["name"],
                        plants[i]["height"], plants[i]["age"]))
        elements[i].show()
    return (elements)


if __name__ == "__main__":
    plants = [
        {"name": "Rose", "height": 25,  "age": 30},
        {"name": "Oak", "height": 200, "age": 365},
        {"name": "Cactus", "height": 5,   "age": 90},
        {"name": "Sunflower", "height": 80,  "age": 45},
        {"name": "Fern", "height": 15,  "age": 120}]
    pl = Plant("a", 0, 0)
    pl.grow()
    create_plants(plants)
