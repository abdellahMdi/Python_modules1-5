class Plant:
    def __init__(self, plant, height, days):
        self.plant = plant
        self.height = height
        self.days = days

    def show(self):
        print(f"{self.plant}: {self.height}cm, {self.days} days old")


if __name__ == "__main__":
    rose = Plant("Rose", 25, 30)
    sunflower = Plant("Sunflower", 80, 45)
    cactus = Plant("Cactus", 15, 45)
    print("=== Garden Plant Registry ===")
    rose.show()
    sunflower.show()
    cactus.show()
