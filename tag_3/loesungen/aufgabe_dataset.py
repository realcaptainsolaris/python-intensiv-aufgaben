def check_values(values: list[float], interval: tuple[float, float]) -> bool:
    """Prüfe, ob Werte im geschlossenen Intervall vorhanden sind."""
    a, b = interval
    return all(a <= value <= b for value in values)


values = [2, 2.2, 4, 2.3, 1.1]
interval = (1, 5.2)

result = check_values(values, interval)
print(f"Die Daten sind korrekt: {result}")

assert check_values([2, 2.2, 4, 2.3], (1, 5.3)) is True
assert check_values([2, 2.2, 4, 2.3, 0.1], (1, 5.3)) is False
assert check_values([1, 5.3], (1, 5.3)) is True
assert check_values([1.0, 3.2, 5.3], (1, 5.3)) is True
assert check_values([0.99], (1, 5.3)) is False
assert check_values([5.31], (1, 5.3)) is False
assert check_values([], (1, 5.3)) is True
