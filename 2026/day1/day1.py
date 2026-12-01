from collections import defaultdict
import heapq
import math

ids = defaultdict(int)

with open("input.txt") as f:
    for l in f:
        ids[int(l)] += 1
        
print("Part 1:", math.prod(heapq.nlargest(3, ids, key=ids.get)))
print("Part 2:", math.prod(heapq.nsmallest(3, ids, key=ids.get)))
