class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = sorted(nums)
        res=[]
        for i in range(len(n)):
            if i>0 and n[i]==n[i-1]:
                continue
            l=i+1
            r=(len(n)-1)
            while l<r:
                if n[l]+n[r]+n[i]==0:
                    res.append([n[i],n[l],n[r]])
                    l=l+1
                    r=r-1
                    while l<r and n[l]==n[l-1]:
                        l=l+1
                elif n[l]+n[r]+n[i]>0:
                    r=r-1
                elif n[l]+n[r]+n[i]<0:
                    l=l+1
        return res




