inp = input()

l = len(inp)

waypoint = "roygbv"*(l+1)*6

# part 1
# count = 0
# curr = 0
#
# for step in inp:
#     dis = 0
#     for i in range(curr+1, len(waypoint)):
#         if waypoint[i] == step:
#             dis+=(i-curr)
#             curr = i
#             break
#     count += dis

# part 2


freq = [0]*6

count = 0

dic = {"r":0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5}

for step in inp:
    freq[dic[step]]+=1

for i in range(6):
    if freq[i] == 0:
        continue
    if i == 0:
        count += (freq[i]*6)
    else:
        count += (freq[i]-1)*6
    j = i+1
    while j<6 and freq[j]==0:
        j+=1
    if j<6:
        count += (6-j+i)

print(count)
