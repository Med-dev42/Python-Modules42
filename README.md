# Python Modules

My work for the Python modules at 42 or 1337. Each module is in its own folder,
with one sub-folder for each exercise.

**Author:** Moahmed lazar
**Python:** 3.10 or later
**Code style:** flake8 and mypy (type hints everywhere)

## Modules

| Module | Topic | Main ideas |
|---|---|---|
| Module 01 | Code Cultivation (garden systems) | OOP, classes, encapsulation |
| Module 02 | Custom exceptions | `GardenError`, `PlantError`, `WaterError`, cleanup |
| Module 03 | Data Quest | collection, import modules  |
| Module 04 | Digital Preservation in the Cyber Archives | open operation  |
| Module 05 | Code Nexus | abstract classes, method overriding, and subtype polymorphism |
| Module 06 | Packages (`alchemy`) | `__init__.py`, relative imports, circular imports |
| Module 07 | DataDeck (`ex0`, `ex1`, `ex2`) | Abstract classes, Abstract Factory, Strategy |
| Module 08 | The Matrix (`ex0`, `ex1`, `ex2`) | venv, pip, Poetry, `.env` files |
| Module 09 | Pydantic (`ex0`, `ex1`, `ex2`) | `BaseModel`, `Field`, `model_validator` |
| Module 10 | `lambda`, `map`, `filter`, closures | Higher-order functions, `functools` |

## Module 01: Code Cultivation

Object-oriented garden systems.

- `ft_plant_factory`: plant classes and creation logic
- `garden_security`: access control patterns
- `plant_types`, `garden_analytics`: OOP fundamentals (encapsulation,
  inheritance)

## Module 02: Garden Exceptions

Custom exception hierarchy for a watering system.

- `GardenError` as the base class, with `PlantError` and `WaterError`
  inheriting from it
- A watering routine that cleans up properly even when an exception is
  raised (`try` / `finally`)


## Module 03: Data Quest

Working with collections and imported modules.

- Core collection types (lists, dicts, sets, tuples) and their methods
- Importing and using standard library modules

## Module 04: Digital Preservation in the Cyber Archives

File handling with the `open` operation.

- Opening, reading, writing, and closing files safely
- Using `with` to guarantee files are closed even on error

## Module 05: Code Nexus

Abstract classes and polymorphism.

- Abstract classes and method overriding
- Subtype polymorphism: different subclasses responding to the same
  interface in their own way

## Module 06: Alchemy package

A small package called `alchemy` to practice imports.

- `import alchemy.elements` and `from alchemy.elements import create_air`
- `alchemy/__init__.py` shows only some functions (`create_air`, not
  `create_earth`)
- Sub-packages: `grimoire` (circular import test) and `transmutation`

Run: `python3 ft_alembic_3.py`

## Module 07: DataDeck

A creature card game to learn design patterns.

- **ex0: Creature Factory.** Abstract Factory: `FlameFactory`, `AquaFactory`.
- **ex1: Capabilities.** `HealCapability` and `TransformCapability`, added with
  multiple inheritance. They do not inherit from `Creature`.
- **ex2: Abstract Strategy.** `NormalStrategy`, `AggressiveStrategy`,
  `DefensiveStrategy`, and a custom `InvalidStrategyError`.

Run:

```bash
python3 battle.py       # ex0
python3 capacitor.py    # ex1
python3 tournament.py   # ex2
```

## Module 08: The Matrix

- **ex0 `construct.py`:** detects a virtual environment with
  `sys.prefix != sys.base_prefix`.
- **ex1 `loading.py`:** checks packages with `importlib`, uses numpy, pandas and
  matplotlib, and compares pip and Poetry.
- **ex2 `oracle.py`:** reads settings from environment variables and `.env`
  with `python-dotenv`. It never prints the secret `API_KEY`.

Run:

```bash
python3 -m venv matrix_env
source matrix_env/bin/activate
pip install -r requirements.txt     # or: poetry install
python3 loading.py                  # or: poetry run python loading.py
```

For ex2, copy the example file first:

```bash
cp .env.example .env
python3 oracle.py
MATRIX_MODE=production python3 oracle.py   # system variable wins over .env
```

`.env` is in `.gitignore` because it has secrets.
Never commit `matrix_env/`.

## Module 09: Pydantic

Space mission validation: `Enum`, `Field(ge=..., le=...)`, `datetime`, and
`@model_validator` for rules that use many fields.

- **ex0:** `SpaceStation`, basic `Field` constraints
- **ex1:** `AlienContact`, custom rules with `@model_validator(mode="after")`
- **ex2:** `SpaceMission` with a nested `list[CrewMember]`

Run:

```bash
python3 ex0/space_station.py
python3 ex1/alien_contact.py
python3 ex2/space_crew.py
```

## Module 10: Functional programming

- `sorted`, `filter`, `map` with `lambda`
- Higher-order functions: functions that take or return functions
- Closures and `functools` (`reduce`, `partial`)

## Quality checks

```bash
flake8 .
mypy .
```

## Notes

- One virtual environment per project.
- Do not commit `.env`, `matrix_env/`, `__pycache__/` or `*.png`.
- I can explain every line of my code.
