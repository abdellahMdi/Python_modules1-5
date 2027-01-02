class Plant:
    def __init__(self, plant: str, height: int = 0, days: int = 0):
        self._plant = plant
        if height >= 0:
            self._height = height
        else:
            print("Error, height can't be negative")
        if days >= 0:
            self._days = days
        else:
            print("Error, age can't be negative")

    def show(self):
        print(f"{self._plant}: {self._height}cm, {self._days} days old")

    def grow(self):
        self._height = round(self._height + 0.8, 1)

    def age(self):
        self._days = self._days + 1

    def set_height(self, new_heigth):
        if new_heigth >= 0:
            self._height = new_heigth
        else:
            print("Height update rejected")

    def set_days(self, new_age):
        if new_age >= 0:
            self._days = new_age
	      else:
            print("Age update rejected")

    def get_height(self):
        return self._days
