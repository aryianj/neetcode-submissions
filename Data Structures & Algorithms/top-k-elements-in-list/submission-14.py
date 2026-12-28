class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hm = defaultdict(int)

        for n in nums:
            hm[n] += 1

        hm = {k: v for k, v in sorted(hm.items(), key=lambda item:item[1], reverse=True)}
        return list(hm.keys())[:k]
        