import sys

if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    all_avs = sys.argv[1:]
    items: dict[str, int] = {}
    for arg in all_avs:
        if arg.count(":") != 1:
            print(f"Error - invalid parameter '{arg}'")
            continue
        name, value = arg.split(":")
        if name == "":
            print(f"Error - invalid parameter '{arg}'")
            continue
        try:
            values = int(value)
        except ValueError as e:
            print(f"Quantity error for '{name}': {e}")
            continue
        if values < 0:
            print(f"Quantity error for '{name}': negative quantity")
            continue
        if name in items:
            print(f"Redundant item '{name}' - discarding")
            continue
        items[name] = values

    total = sum(items.values())
    print(f"Got inventory: {items}")
    print(f"Item list: {list(items.keys())}")
    print(f"Total quantity of the {len(items)} items: {total}")
    if total != 0:
        for name in items:
            percent = items[name] / total * 100
            print(f"Item {name} represents {round(percent, 1)}%")
    if len(items) > 0:
        name_big = list(items.keys())[0]
        value_big = items[name_big]
        for name in items:
            if items[name] > value_big:
                name_big = name
                value_big = items[name]
        print(f"Item most abundant: {name_big} with quantity {value_big}")
        name_mini = name_big
        value_mini = value_big
        for name in items:
            if items[name] < value_mini:
                name_mini = name
                value_mini = items[name]
        print(f"Item least abundant: {name_mini} with quantity {value_mini}")
    items.update({"magic_item": 1})
    print(f"Updated inventory: {items}")
