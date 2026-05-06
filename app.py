import json
import argparse
import sys


def findCheapestPrice(n, flights, src, dst, k):
    prices = [float("inf")] * n
    prices[src] = 0

    for _ in range(k + 1):

        temp = prices[:]

        for u, v, w in flights:

            if prices[u] == float("inf"):
                continue

            if prices[u] + w < temp[v]:
                temp[v] = prices[u] + w

        prices = temp

    return -1 if prices[dst] == float("inf") else prices[dst]


def main():
    parser = argparse.ArgumentParser(
        description="Find cheapest flight within K stops from a JSON input file."
    )
    parser.add_argument("file", help="Path to JSON input file")
    args = parser.parse_args()

    try:
        with open(args.file, "r") as f:
            data = json.load(f)
    except Exception as e:
        print(f"Error reading JSON file: {e}", file=sys.stderr)
        sys.exit(1)

    required_keys = {"n", "flights", "src", "dst", "k"}
    if not required_keys.issubset(data):
        print(f"JSON must contain keys: {required_keys}", file=sys.stderr)
        sys.exit(1)

    result = findCheapestPrice(
        data["n"], data["flights"], data["src"], data["dst"], data["k"]
    )

    print(result)


if __name__ == "__main__":
    main()
