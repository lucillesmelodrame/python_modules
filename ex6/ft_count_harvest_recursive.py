def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))
    counter(1, days)


def counter(curr: int, days: int):
    print("Day " + str(curr))
    if curr == days:
        print("Harvest time!")
    else:
        counter(curr + 1, days)
