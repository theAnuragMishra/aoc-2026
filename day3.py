import sys
# part 1

grid = [line.strip() for line in sys.stdin if line.strip()]

m = len(grid)
n = len(grid[0])
count = 0

for i in range(m):
    for j in range(n):
        if grid[i][j] != '#':
            continue
        for k in range(j+1, n):
            if grid[i][k] != '#':
                continue
            side = k - j
            if i+side<m and grid[i+side][j] == '#' and grid[i+side][k]=='#':
                count+=1



# part 2
cnt = 0

for i in range(m):
    for j in range(n):
        if grid[i][j]=='#':
            for k in range(i+1, m):
                for l in range(n):
                    if l == j:
                        continue
                    if grid[k][l]=='#':
                        x = abs(k-i)
                        y = abs(l-j)
                        if l < j:
                            if i+y < m and k+y < m and j+x < n and l+x < n and grid[i+y][j+x]=='#' and grid[k+y][l+x]=='#':
                                cnt+=1
                        if l>j:
                            if i-y >=0 and j+x <n and k-y >=0 and l+x <n and grid[i-y][j+x]=='#' and grid[k-y][l+x]=='#':
                                cnt+=1




print(count + cnt//2)
