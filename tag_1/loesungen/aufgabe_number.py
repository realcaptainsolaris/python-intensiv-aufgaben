import random

# Zufallszahl zwischen 1 und 8 (einschließlich)
random_number = random.randint(1, 8)

# Wertebereich bestimmen
if random_number >= 6:
    print(f"Die gewürfelte Zahl {random_number} liegt im Wertebereich a.")
elif random_number >= 3:
    print(f"Die gewürfelte Zahl {random_number} liegt im Wertebereich b.")
else:
    print(f"Die gewürfelte Zahl {random_number} liegt im Wertebereich c.")
