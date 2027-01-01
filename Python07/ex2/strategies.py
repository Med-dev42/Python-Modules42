from .abc_class import BattleStrategy, InvalidStrategyError
from ex0.creature import Creature
from ex1.capabilities import HealCapability, TransformCapability


class NormalStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return True

    def act(self, creature: Creature) -> str:
        return creature.attack()


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> str:
        if not isinstance(creature, TransformCapability):
            raise InvalidStrategyError("Battle error, aborting tournament:"
                                       f" Invalid Creature '{creature.name}'"
                                       " for this aggressive strategy")
        return "\n".join([creature.transform(), creature.attack(),
                          creature.revert()])


class DefensiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, HealCapability)

    def act(self, creature: Creature) -> str:
        if not isinstance(creature, HealCapability):
            raise InvalidStrategyError("Battle error, aborting tournament:"
                                       f" Invalid Creature '{creature.name}'"
                                       " for this defensive strategy")
        return "\n".join([creature.attack(), creature.heal()])
