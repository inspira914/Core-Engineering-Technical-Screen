def sort(width, height, length, mass):
    bulky = (width * height * length >= 1_000_000) or any(d >= 150 for d in (width, height, length))
    heavy = mass >= 20

    if bulky and heavy:
        return "REJECTED"
    if bulky or heavy:
        return "SPECIAL"
    return "STANDARD"
