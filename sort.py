def sort(width, height, length, mass):
    """
    Sort a package into the correct stack based on its dimensions and mass.

    Args:
        width (int|float): package width in cm
        height (int|float): package height in cm
        length (int|float): package length in cm
        mass (int|float): package mass in kg

    Returns:
        str: "STANDARD", "SPECIAL", or "REJECTED"
    """
    volume = width * height * length

    # Check bulky and heavy conditions
    bulky = True if (volume >= 1_000_000 or width >= 150 or height >= 150 or length >= 150) else False
    heavy = True if mass >= 20 else False

    if bulky and heavy:
        return "REJECTED"
    return "SPECIAL" if (bulky or heavy) else "STANDARD"


if __name__ == "__main__":
    # Quick demo run
    print(sort(50, 50, 50, 10))     # STANDARD
    print(sort(200, 50, 50, 10))    # SPECIAL (bulky)
    print(sort(50, 50, 50, 25))     # SPECIAL (heavy)
    print(sort(200, 200, 200, 30))  # REJECTED (both)
