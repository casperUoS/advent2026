# from calendar import error
from itertools import permutations, product

with open('data.txt') as f:
    data = f.readlines()

letters = ["r","o","y","g","b","v"]

# candidate_letters = set(data[0])
# print(candidate_letters)

def repeat_to_length(s, wanted):
    return (s * (wanted//len(s) + 1))[:wanted]

total = 0

def get_candidate_barcode(code):
    code = code.replace("\n", "")
    candidate_letters = set(code)
    is_not_thing = lambda x: x is not "?"
    candidate_letters = list(filter(is_not_thing, candidate_letters))
    if len(candidate_letters) == 0:
        return 1
    for i in range(len(candidate_letters),len(code)+1):
        perms = product(candidate_letters,repeat=i)
        perms = list(perms)
        contains_all = lambda x: set(x).issubset(candidate_letters)
        perms = list(filter(contains_all,perms))
        # print(perms)
        for seq in perms:
            # print(seq)
            candidate_barcode = repeat_to_length(seq, len(code))
            flag = True
            for i, c in enumerate(code):
                if c == "?":
                    continue
                if c != candidate_barcode[i]:
                    flag = False
            if flag == True:
                return len(seq)
    print("ERROOOR")
    return 0

for code in data:
    total += get_candidate_barcode(code)

# print(get_candidate_barcode(data[3]))

print(total)
