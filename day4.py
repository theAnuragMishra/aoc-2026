import sys
# part 1

lines = [line.strip() for line in sys.stdin if line.strip()]

#part 2
l = ["".join(lines)]

count = 0

for line in l:
    sz = 1
    while sz <= len(line):
        repeat = list(line[:sz])
        found = True
        for i in range(len(line)):
            if line[i] != '?' and repeat[i%sz] != '?' and line[i] != repeat[i%sz]:
                found = False
                break
            if repeat[i%sz] == '?' and line[i]!='?':
                repeat[i%sz] = line[i]
        if found:
            # print(sz)
            count += sz
            break
        sz+=1

print(count)
