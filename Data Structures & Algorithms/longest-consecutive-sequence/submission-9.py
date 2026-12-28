class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        longest=0
        for i in num_set:
            if i-1 not in num_set:
                count=1

                while count+i in num_set:
                    count+=1
                longest = max(longest,count)
        return longest




