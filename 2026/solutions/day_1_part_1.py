"""
478
401
...
463
"""

from collections import Counter
from heapq import heappush, heappushpop

def findTopKFrequencies(nums, k):
    frequencies = Counter(nums)
    minheap = []
    
    for id, freq in frequencies.items():
        if len(minheap) < k:
            heappush(minheap, (freq, id))
        else:
            heappushpop(minheap, (freq, id))
    
    return [id for _, id in minheap]

ids = [int(line) for line in ids_str.split()]
top_3_ids = findTopKFrequencies(ids, 3)


final = 1
for id in top_3_ids:
    final *= id

print(final)
