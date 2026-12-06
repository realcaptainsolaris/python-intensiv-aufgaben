"""
BODY MASS INDEX
"""

weight = int(input("Bitte das Gewicht in Gramm eingeben zb. 95000: "))
height = int(input("Bitte die Grösse in cm eingeben: zb. 180: "))

# Umrechnen der Werte in kg und m
weight_kg = weight / 1000
height_m = height / 100

# BMI ausrechnen
bmi = round(weight_kg / (height_m**2), 2)
print("BMI: ", bmi)
