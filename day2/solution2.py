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
print(len(data))
distance = len(data) * 6 - 5 - 1
print(distance)