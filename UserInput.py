# Temperature Converter Program
# Your Name: Jaden Beeler
# Date: 8/26/2025

# Print a welcome message
print("=== Temperature Converter ===")
print("Convert Celsius to Fahrenheit")
print()

# TODO: Get temperature in Celsius from user
# Hint: Use input() with a prompt
celsius = input("Enter temperature in Celsius: ")

# TODO: Convert the input string to a number
# Hint: Should you use int() or float()?
C=float(celsius)

# TODO: Calculate Fahrenheit
# Formula: F = C × 9/5 + 32
F = (C * 9) / 5 + 32

# TODO: Display the result
# Show both the Celsius and Fahrenheit values
print (celsius, "Celsius", F, "Fahrenheit")

print()
print("Thank you for using the Temperature Converter!")