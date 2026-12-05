class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        # 1. Count frequencies
        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        # 2. Sort by frequency (descending)
        sorted_freq = sorted(freq, key=freq.get, reverse=True)

        # 3. Return the top k elements
        return sorted_freq[:k]