def ft_water_reminder():
    days = int(input("Day since last watering: "))
    if days > 2:
        input("Water the plants!")
    else:
        input("Plants are fine")
