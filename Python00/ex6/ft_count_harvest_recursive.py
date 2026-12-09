def ft_recursive_days(i, res):
    if (i > res):
        return
    print(f"Day {i}")
    ft_recursive_days(i + 1, res)


def ft_count_harvest_recursive():
    res = int(input("Days until harvest: "))
    i = 1
    ft_recursive_days(i, res)
    print("Harvest time!")
