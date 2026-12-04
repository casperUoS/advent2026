with open('data.txt') as f:
    data = f.read()

def remainder_set_thing(data):
    data = data.replace("\n", "")
    colour_dict = { 'r': [], 'o': [], "y": [], "g": [], "b": [], "v": [] }
    for i in range(len(data)):
        if data[i] != "?":
            colour_dict[data[i]].append(i+1)
    for i in range(1,len(data)):
        temp = []
        div_func = lambda x: x % i
        for x in colour_dict:
            values = set(list(map(div_func, colour_dict[x])))
            if len(values) != 0:
                temp.append(values)
        if len(list(set().union(*temp))) == sum(list(map(len,temp))):
            return i
    return -1

barcode_length = remainder_set_thing(data)
print(barcode_length)
