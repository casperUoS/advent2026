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
                if j + (k-i) > n_columns-1:
                    break
                if data[k][j] == '.':
                    continue
                elif data[k][j+(k-i)] == '#' and data[i][j+(k-i)] == '#':
                        count += 1

print(count)

