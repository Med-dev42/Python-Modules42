from ex0.creature import Creature
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex1.capabilities import HealCapability, TransformCapability


def test_healing(creature: Creature) -> None:
    print(creature.describe())
    print(creature.attack())
    if isinstance(creature, HealCapability):
        print(creature.heal())


def test_transforming(creature: Creature) -> None:
    print(creature.describe())
    print(creature.attack())
    if isinstance(creature, TransformCapability):
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())


if __name__ == "__main__":
    print("Testing Creature with healing capability")
    healing = HealingCreatureFactory()
    print("base:")
    test_healing(healing.create_base())
    print("evolved:")
    test_healing(healing.create_evolved())

    print("\nTesting Creature with transform capability")
    transform = TransformCreatureFactory()
    print("base:")
    test_transforming(transform.create_base())
    print("evolved:")
    test_transforming(transform.create_evolved())
