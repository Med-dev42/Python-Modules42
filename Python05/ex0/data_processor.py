from typing import Any
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    def __init__(self) -> None:
        self._data: list[str] = []
        self._count: int = 0

    def output(self) -> tuple[int, str]:
        if not self._data:
            raise IndexError("No data to output")
        item = self._data.pop(0)
        rank = self._count
        self._count += 1
        return rank, item

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, str) and len(data) > 0:
            return True
        if isinstance(data, list) and len(data) > 0:
            for x in data:
                if not isinstance(x, str):
                    return False
            return True
        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        if isinstance(data, str):
            self._data.append(data)
        else:
            self._data.extend(data)


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, dict) and len(data) > 0:
            has_required_keys = (
                isinstance(data.get("log_level"), str)
                and isinstance(data.get("log_message"), str)
            )
            all_strings = all(
                isinstance(k, str) and isinstance(v, str)
                for k, v in data.items()
            )
            return has_required_keys and all_strings
        if isinstance(data, list) and len(data) > 0:
            for item in data:
                if not self.validate(item):
                    return False
            return True
        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        if isinstance(data, dict):
            self._data.append(f"{data['log_level']}: {data['log_message']}")
        else:
            for item in data:
                self._data.append(f"{item['log_level']}: "
                                  f"{item['log_message']}")


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, bool):
            return False
        if isinstance(data, (int, float)):
            return True
        if isinstance(data, list) and len(data) > 0:
            for ite in data:
                if isinstance(ite, bool) or not isinstance(ite, (int, float)):
                    return False
            return True
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        if isinstance(data, (int, float)):
            self._data.append(str(data))
        else:
            for item in data:
                self._data.append(str(item))


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===", end="\n\n")
    print("Testing Numeric Processor...")
    data: DataProcessor
    data = NumericProcessor()
    print(f"Trying to validate input '42': {data.validate(42)}")
    print(f"Trying to validate input 'Hello': {data.validate('Hello')}")
    print("Test invalid ingestion of string 'foo' without prior validation:")
    try:
        data.ingest("foo")
    except ValueError as err:
        print(f"Got exception: {err}")
    print("Processing data: [1, 2, 3, 4, 5]")
    print("Extracting 3 values...")
    data.ingest([1, 2, 3, 4, 5])
    for i in range(3):
        key, value = data.output()
        print(f"Numeric value {key}: {value}")
    data = TextProcessor()
    print("\nTesting Text Processor...")
    print(f"Trying to validate input '42': {data.validate(42)}")
    print("Processing data: ['Hello', 'Nexus', 'World']")
    data.ingest(['Hello', 'Nexus', 'World'])
    print("Extracting 1 value...")
    key, value = data.output()
    print(f"Text value {key}: {value}")

    print("\nTesting Log Processor...")
    data = LogProcessor()
    print(f"Trying to validate input 'hello': {data.validate('hello')}")
    logs = [
        {"log_level": "NOTICE", "log_message": "Connection to server"},
        {"log_level": "ERROR", "log_message": "Unauthorized access!!"},
    ]
    print(f"Processing data: {logs}")
    data.ingest(logs)
    print("Extracting 2 values...")
    for i in range(2):
        rank, value = data.output()
        print(f"Log entry {rank}: {value}")
