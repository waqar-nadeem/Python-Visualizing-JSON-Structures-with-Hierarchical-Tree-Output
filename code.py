import json

def visualize(data, indent=0):
    prefix = " " * indent
    if isinstance(data, dict):
        for key, value in data.items():
            print(f"{prefix}{key}:")
            visualize(value, indent + 4)
    elif isinstance(data, list):
        for i, item in enumerate(data):
            print(f"{prefix}[{i}]")
            visualize(item, indent + 4)
    else:
        print(f"{prefix}{data}")

def main():
    with open("input.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    visualize(data)

if __name__ == "__main__":
    main()
