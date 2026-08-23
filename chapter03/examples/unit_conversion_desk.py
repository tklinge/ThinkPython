"""Unit conversion desk: turn one metric measurement into three imperial ones.

Chapter 3 worked example combining earlier material: variables,
assignment, and expression evaluation from Chapters 2 and 3, with
input() and float() to read a number, and string concatenation plus
multi-argument print() in the report.
"""

# Conversion factors: how many imperial units are in one metric unit.
MILES_PER_KM = 0.621371
POUNDS_PER_KG = 2.204623
GALLONS_PER_LITER = 0.264172

# Read one value; input() always returns a string, so convert it.
value_input: str = input("Enter a value to convert: ")
value: float = float(value_input)

# Evaluate three conversion expressions.
miles: float = value * MILES_PER_KM
pounds: float = value * POUNDS_PER_KG
gallons: float = value * GALLONS_PER_LITER

# Print a report using string concatenation and multi-argument prints.
print("Unit conversion desk")
print("-" * 24)
print("If " + str(value) + " is a length in kilometers,")
print("  it is", miles, "miles")
print("If " + str(value) + " is a mass in kilograms,")
print("  it is", pounds, "pounds")
print("If " + str(value) + " is a volume in liters,")
print("  it is", gallons, "US gallons")
