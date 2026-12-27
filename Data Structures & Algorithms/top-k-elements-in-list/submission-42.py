import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq = {}

        for n in nums:
            if n not in freq:
                freq[n] = 1
            else:
                freq[n] += 1
        li = [[] for _ in range(len(nums)+1)]
        
        for key, value in freq.items():
            li[value].append(key)

        res = []
        for i in range(len(li)-1, -1, -1):
            for j in li[i]:
                res.append(j)
                if len(res) == k:
                    return res
        
