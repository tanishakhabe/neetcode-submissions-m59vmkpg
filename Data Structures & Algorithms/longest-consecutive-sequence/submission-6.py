class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: return 0

        max_len = curr_len = 1
        nums_set = set(nums)
        seq_starts_dict = dict()
        
        for num in nums:
            if num not in seq_starts_dict:  
                curr_start = num
                curr_len = 1
                while curr_start + 1 in nums_set:
                    seq_starts_dict[curr_start] = num
                    curr_len += 1
                    curr_start += 1
                max_len = max(max_len, curr_len)
        return max_len


        