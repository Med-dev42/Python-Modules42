from ex0 import CreatureFactory, FlameFactory, AquaFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import (
    BattleStrategy, InvalidStrategyError,
    NormalStrategy, AggressiveStrategy, DefensiveStrategy,
)


def battle(
    opponents: list[tuple[CreatureFactory, BattleStrategy]]
) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    for i in range(len(opponents)):
        for j in range(i + 1, len(opponents)):
            factory_a, strat_a = opponents[i]
            factory_b, strat_b = opponents[j]
            creature_a = factory_a.create_base()
            creature_b = factory_b.create_base()

            print()
            print("* Battle *")
            print(creature_a.describe())
            print("vs.")
            print(creature_b.describe())
            print("now fight!")
            try:
                result_a = strat_a.act(creature_a)
                result_b = strat_b.act(creature_b)
            except InvalidStrategyError as e:
                print(e)
                return
            print(result_a)
            print(result_b)


def show(title: str, labels: list[str]) -> None:
    print(title)
    print("[ " + ", ".join(f"({label})" for label in labels) + " ]")


if __name__ == "__main__":
    flame = FlameFactory()
    aqua = AquaFactory()
    healing = HealingCreatureFactory()
    transform = TransformCreatureFactory()

    normal = NormalStrategy()
    aggressive = AggressiveStrategy()
    defensive = DefensiveStrategy()

    show("Tournament 0 (basic)",
         ["Flameling+Normal", "Healing+Defensive"])
    battle([(flame, normal), (healing, defensive)])

    print()
    show("Tournament 1 (error)",
         ["Flameling+Aggressive", "Healing+Defensive"])
    battle([(flame, aggressive), (healing, defensive)])

    print()
    show("Tournament 2 (multiple)",
         ["Aquabub+Normal", "Healing+Defensive", "Transform+Aggressive"])
    battle([(aqua, normal), (healing, defensive), (transform, aggressive)])
