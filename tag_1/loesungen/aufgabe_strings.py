# Aufgabe 1

# hostname = input("Bitte geben Sie einen Hostnamen ein: ")
hostname = "webdev"

if len(hostname) % 4 == 0:
    hostname = hostname[::-1]

print(hostname)


# Aufgabe 2

# eingabe = input("Bitte geben Sie zwei Servernamen ein: ")
eingabe = "webdev db01"

server1, server2 = eingabe.split()

ergebnis = server2[:2] + server1[2:] + " " + server1[:2] + server2[2:]

print(ergebnis)


# Aufgabe 3

# dateiname = input("Bitte geben Sie einen Dateinamen ein: ")
dateiname = "systemlog"

if len(dateiname) < 3:
    print(dateiname)
elif dateiname.endswith("log"):
    print(dateiname + "1")
else:
    print(dateiname + "log")
