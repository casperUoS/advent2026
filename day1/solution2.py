import numpy as np

file = open("input.txt", "r")
data = file.read()
data_split = list(map(int, data.split("\n")))
hist = np.bincount(data_split)
hist = list(map(lambda x: 999 if x == 0 else x, hist))
total=1
for i in range(3):
    id = np.argmin(hist)
    print(id)
    total *= id
    hist[id] = 999
print("total:", total)