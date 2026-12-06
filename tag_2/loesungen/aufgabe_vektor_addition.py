vector_1_str = input("Bitte gebe die Werte für den Vektor 1 an: ").split(",")
vector_2_str = input("Bitte gebe die Werte für den Vektor 2 an: ").split(",")

vector_1 = []
vector_2 = []
vector_3 = []

for element in vector_1_str:
    vector_1.append(int(element))

for element in vector_2_str:
    vector_2.append(int(element))

if len(vector_1) != len(vector_2):
    print("Die Vektoren haben nicht die gleiche Länge!")
else:
    for i in range(len(vector_1)):
        v = vector_1[i] + vector_2[i]
        vector_3.append(v)

    print(f"der neue Vektor ist: {vector_3}")
