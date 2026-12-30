def dayx(current, days):
    if current <= days:
        print("Day", current)
        dayx(current + 1, days)
    else:
        print("Harvest time!")


def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))
    dayx(1, days)
