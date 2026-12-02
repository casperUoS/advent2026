import numpy as np

file = open("input.txt", "r")
data = file.read()
data_split = list(map(int, data.split("\n")))
hist = np.bincount(data_split)
total=1
for i in range(3):
    id = np.argmax(hist)
    print(id)
    total *= id
    hist[id] = 0
print("total:", total)