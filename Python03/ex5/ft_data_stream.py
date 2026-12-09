import random
import typing


def gen_event() -> typing.Generator:
    players = ["alice", "bob", "charlie", "dylan"]
    actions = ["run", "eat", "sleep", "grab", "move",
               "climb", "swim", "release", "use"]
    while True:
        yield (random.choice(players), random.choice(actions))


def consume_event(events: list) -> typing.Generator:
    while len(events) > 0:
        item = random.choice(events)
        events.remove(item)
        yield item


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    stream = gen_event()
    for i in range(1000):
        name, action = next(stream)
        print(f"Event {i}: Player {name} did action {action}")

    events = []
    for i in range(10):
        events.append(next(stream))
    print(f"Built list of 10 events: {events}")

    for item in consume_event(events):
        print(f"Got event from list: {item}")
        print(f"Remains in list: {events}")
