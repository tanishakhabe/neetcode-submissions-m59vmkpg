class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter
        freqs = Counter(nums)

        import heapq

        freq_items = [(freq, num) for num, freq in freqs.items()]
        
        heapq.heapify(freq_items)
        while len(freq_items) > k: 
            heapq.heappop(freq_items)
        
        return [num for (freq, num) in freq_items]
