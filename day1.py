import sys
from collections import Counter

freq = Counter(map(int, sys.stdin.read().split()))

ans = 1

# part 1
# for n in freq.most_common(3):
#     ans *= n[0]
#
# part 2

for n in freq.most_common()[-3:]:
    ans*=n[0]

print(ans)
