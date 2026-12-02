f = open("data.txt","r")
data = f.read()

colour_dict = {
    'r' : 1,
    'o' : 2,
    "y" : 3,
    "g" : 4,
    "b" : 5,
    "v" : 6,
}

data = list(data)
prev = 'r'
distance = 0
for x in data:
    diff = colour_dict[x] - colour_dict[prev]
    if diff < 1:
        diff = 6 + diff
    prev = x
    distance += diff
print(distance)