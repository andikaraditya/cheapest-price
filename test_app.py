import json
import pytest
from app import findCheapestPrice


def load_example(filename):
    with open(filename, "r") as f:
        data = json.load(f)
    return data


def test_example_1():
    data = load_example("example_1.json")
    result = findCheapestPrice(data["n"], data["flights"], data["src"], data["dst"], data["k"])
    assert result == 700


def test_example_2():
    data = load_example("example_2.json")
    result = findCheapestPrice(data["n"], data["flights"], data["src"], data["dst"], data["k"])
    assert result == 200


def test_example_3():
    data = load_example("example_3.json")
    result = findCheapestPrice(data["n"], data["flights"], data["src"], data["dst"], data["k"])
    assert result == 500
