
# -----------------------------
# LENGTH CONVERSIONS
# -----------------------------
def length_converter(value, from_unit, to_unit):
    units = {
        "m": 1,
        "cm": 0.01,
        "km": 1000,
        "mm": 0.001,
        "inch": 0.0254,
        "ft": 0.3048,
        "yard": 0.9144
    }

    value_in_meters = value * units[from_unit]
    return value_in_meters / units[to_unit]


# -----------------------------
# WEIGHT CONVERSIONS
# -----------------------------
def weight_converter(value, from_unit, to_unit):
    units = {
        "kg": 1,
        "g": 0.001,
        "mg": 0.000001,
        "lb": 0.453592,
        "oz": 0.0283495
    }

    value_in_kg = value * units[from_unit]
    return value_in_kg / units[to_unit]


# -----------------------------
# TEMPERATURE CONVERSIONS
# -----------------------------
def temperature_converter(value, from_unit, to_unit):

    if from_unit == to_unit:
        return value

    # Convert to Celsius first
    if from_unit == "f":
        value = (value - 32) * 5/9
    elif from_unit == "k":
        value = value - 273.15

    # Convert from Celsius to target
    if to_unit == "f":
        return (value * 9/5) + 32
    elif to_unit == "k":
        return value + 273.15
    else:
        return value


# -----------------------------
# TIME CONVERSIONS
# -----------------------------
def time_converter(value, from_unit, to_unit):
    units = {
        "sec": 1,
        "min": 60,
        "hr": 3600
    }

    value_in_sec = value * units[from_unit]
    return value_in_sec / units[to_unit]


# -----------------------------
# SPEED CONVERSIONS
# -----------------------------
def speed_converter(value, from_unit, to_unit):
    units = {
        "mps": 1,
        "kmph": 0.277778,
        "mph": 0.44704
    }

    value_in_mps = value * units[from_unit]
    return value_in_mps / units[to_unit]


# -----------------------------
# AREA CONVERSIONS
# -----------------------------
def area_converter(value, from_unit, to_unit):
    units = {
        "sqm": 1,
        "sqft": 0.092903,
        "acre": 4046.86,
        "hectare": 10000
    }

    value_in_sqm = value * units[from_unit]
    return value_in_sqm / units[to_unit]


# -----------------------------
# MAIN MENU
# -----------------------------
def menu():
    print("\n==== UNIT CONVERTER ====")
    print("1. Length")
    print("2. Weight")
    print("3. Temperature")
    print("4. Time")
    print("5. Speed")
    print("6. Area")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "7":
        print("Exiting...")
        return False

    value = float(input("Enter value: "))
    from_unit = input("From unit: ").lower()
    to_unit = input("To unit: ").lower()

    try:
        if choice == "1":
            result = length_converter(value, from_unit, to_unit)

        elif choice == "2":
            result = weight_converter(value, from_unit, to_unit)

        elif choice == "3":
            result = temperature_converter(value, from_unit, to_unit)

        elif choice == "4":
            result = time_converter(value, from_unit, to_unit)

        elif choice == "5":
            result = speed_converter(value, from_unit, to_unit)

        elif choice == "6":
            result = area_converter(value, from_unit, to_unit)

        else:
            print("Invalid choice!")
            return True

        print(f"\nResult: {result:.4f} {to_unit}")

    except KeyError:
        print("Invalid unit entered!")

    return True


# -----------------------------
# RUN PROGRAM
# -----------------------------
if __name__ == "__main__":
    while menu():
        pass
