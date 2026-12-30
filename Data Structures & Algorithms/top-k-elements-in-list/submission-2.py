from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        counts = Counter(nums)

        bucket = [[] for _ in range(len(nums)+1)]
        for num, freq in counts.items():
            bucket[freq].append(num)

        for freq in range(len(nums), -1, -1):
            for num in bucket[freq]:
                res.append(num)
                if len(res) == k:
                    return res

        