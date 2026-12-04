with open('data.txt') as f:
    data = f.readlines()

n_rows = len(data)
n_columns = len(data[0])-1

count = 0

for i in range(n_rows-1):
    for j in range(n_columns-1):
        if data[i][j] == '.':
            continue
        else:
            for k in range(i + 1,n_rows):
                for r in range(j+1):
                    if data[k][r] == '#':
                        rot_diff = j - r
                        if j + (k - i) > n_columns - 1:
                            continue
                        if k + rot_diff > n_rows -1:
                            continue
                        if data[k+rot_diff][j + (k - i) -rot_diff] == '#' and data[i+rot_diff][j + (k - i)] == '#':
                            count += 1

print(count)