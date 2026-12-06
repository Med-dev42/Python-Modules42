import random


def get_all_achievements() -> list[str]:
    return ["Crafting Genius", "World Savior", "Master Explorer",
            "Collector Supreme", "Untouchable", "Boss Slayer",
            "Strategist", "Unstoppable", "Speed Runner",
            "Survivor", "Treasure Hunter", "First Steps",
            "Sharp Mind", "Hidden Path Finder"]


def gen_player_achievements() -> set:
    all_achievements = get_all_achievements()
    count = random.randint(5, 9)
    return set(random.sample(all_achievements, count))


if __name__ == "__main__":
    alice = gen_player_achievements()
    bob = gen_player_achievements()
    charlie = gen_player_achievements()
    dylan = gen_player_achievements()

    print("=== Achievement Tracker System ===\n")
    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")

    all_unique = set.union(alice, bob, charlie, dylan)
    common = set.intersection(alice, bob, charlie, dylan)
    print(f"\nAll distinct achievements: {all_unique}")
    print(f"\nCommon achievements: {common}")

    only_alice = set.difference(alice, set.union(bob, charlie, dylan))
    only_bob = set.difference(bob, set.union(alice, charlie, dylan))
    only_charlie = set.difference(charlie, set.union(alice, bob, dylan))
    only_dylan = set.difference(dylan, set.union(alice, bob, charlie))
    print(f"\nOnly Alice has: {only_alice}")
    print(f"Only Bob has: {only_bob}")
    print(f"Only Charlie has: {only_charlie}")
    print(f"Only Dylan has: {only_dylan}")

    all_set = set(get_all_achievements())
    missing_alice = set.difference(all_set, alice)
    missing_bob = set.difference(all_set, bob)
    missing_charlie = set.difference(all_set, charlie)
    missing_dylan = set.difference(all_set, dylan)
    print(f"\nAlice is missing: {missing_alice}")
    print(f"Bob is missing: {missing_bob}")
    print(f"Charlie is missing: {missing_charlie}")
    print(f"Dylan is missing: {missing_dylan}")
