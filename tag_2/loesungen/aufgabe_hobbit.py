from pprint import pprint

address_list = [
    (
        "salutation",
        "first_name",
        "last_name",
        "street",
        "city",
    ),
    (
        "Mr.",
        "Frodo",
        "Baggins",
        "Bag End 1",
        "Hobbiton",
    ),
    (
        "Mr.",
        "Samwise",
        "Gamgee",
        "Bagshot Row 2",
        "Hobbiton",
    ),
    (
        "Mrs.",
        "Galadriel",
        "Elb",
        "189 Flower Gardens",
        "Lothlorien",
    ),
]

head = address_list.pop(0)
address_dict = {}
for row in address_list:
    address_dict[row[1]] = dict(zip(head, row))


pprint(address_dict, depth=2)
print(address_dict["Frodo"])
print(address_dict["Frodo"]["street"])
print(address_dict["Frodo"]["last_name"])
