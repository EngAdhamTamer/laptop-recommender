"""Knowledge-based laptop recommender (standard library only)."""

NAME = "Adham Tamer"
STUDENT_ID = "220250011"
DOCKER_HUB_USERNAME = "engadhamtamer"

# Catalog exactly as given in the assignment (id, name, price USD, RAM GB,
# storage GB, weight kg, type).
CATALOG = [
    {"id": 1, "name": "Laptop A", "price": 500, "ram": 8, "storage": 256, "weight": 1.5, "type": "Office"},
    {"id": 2, "name": "Laptop B", "price": 800, "ram": 16, "storage": 512, "weight": 2.0, "type": "Gaming"},
    {"id": 3, "name": "Laptop C", "price": 1200, "ram": 32, "storage": 1024, "weight": 2.5, "type": "Gaming"},
    {"id": 4, "name": "Laptop D", "price": 650, "ram": 16, "storage": 512, "weight": 1.3, "type": "Office"},
    {"id": 5, "name": "Laptop E", "price": 400, "ram": 8, "storage": 128, "weight": 1.8, "type": "Student"},
    {"id": 6, "name": "Laptop F", "price": 950, "ram": 16, "storage": 1024, "weight": 1.4, "type": "Office"},
]

# Importance of each requirement in the final similarity score.
WEIGHTS = {"price": 0.30, "ram": 0.25, "storage": 0.15, "weight": 0.10, "type": 0.20}

NUMERIC = ["price", "ram", "storage", "weight"]


def scale_bounds():
    """Min and max of each numeric attribute across the catalog."""
    return {k: (min(l[k] for l in CATALOG), max(l[k] for l in CATALOG)) for k in NUMERIC}


BOUNDS = scale_bounds()


def closeness(value, wanted, low, high):
    """1.0 when the value equals the wanted one, 0.0 at the opposite end of the catalog range."""
    return 1.0 - abs(value - wanted) / float(high - low)


def similarity(laptop, wanted):
    score = 0.0
    for key in NUMERIC:
        low, high = BOUNDS[key]
        score += WEIGHTS[key] * closeness(laptop[key], wanted[key], low, high)
    score += WEIGHTS["type"] * (1.0 if laptop["type"].lower() == wanted["type"].lower() else 0.0)
    return score


def ask():
    wanted = {}
    wanted["price"] = float(input("Budget (USD): "))
    wanted["ram"] = float(input("RAM (GB): "))
    wanted["storage"] = float(input("Storage (GB): "))
    wanted["weight"] = float(input("Max weight (kg): "))
    wanted["type"] = input("Type (Gaming/Office/Student): ").strip()
    return wanted


def main():
    print(NAME)
    print(STUDENT_ID)
    print(DOCKER_HUB_USERNAME)

    wanted = ask()

    ranked = sorted(CATALOG, key=lambda l: similarity(l, wanted), reverse=True)

    print("\nTop 3 recommendations:")
    for position, laptop in enumerate(ranked[:3], start=1):
        print("%d. %s - similarity %.2f" % (position, laptop["name"], similarity(laptop, wanted)))


if __name__ == "__main__":
    main()
