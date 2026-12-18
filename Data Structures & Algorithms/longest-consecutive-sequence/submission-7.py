class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        count=0

        for n in numset:
            if n-1 not in numset:
                counter=1

                while (n+counter) in numset:
                    counter+=1
                count=max(counter,count)
        return count


            
       

