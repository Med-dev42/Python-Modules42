def print_output(strings: str) -> None:
    print(strings)

def test_fun() -> None:
    raise print_output("message")
test_fun()

