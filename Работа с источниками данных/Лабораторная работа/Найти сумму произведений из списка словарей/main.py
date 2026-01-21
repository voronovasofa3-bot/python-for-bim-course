
def task() -> float:
    items = [
        {"score": 0.512, "weight": 1},
        {"score": 0.892, "weight": 2}
    ]
    total = sum(item["score"] * item["weight"] for item in items)
    return round(total, 3)

print(task())