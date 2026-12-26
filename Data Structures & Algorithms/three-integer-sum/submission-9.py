class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n=sorted(nums)
        out=[]
        for i in range(len(n)):
            l=i+1
            r=len(n)-1

            if i>0 and n[i]==n[i-1]:
                continue
       
            while l<r:
                if n[i]+n[l]+n[r]==0:
                    out.append([n[i],n[l],n[r]])
                    l=l+1
                    r=r-1
                    while l<r and n[l]==n[l-1]:
                        l=l+1
            
                elif n[i]+n[l]+n[r] > 0:
                    r=r-1

                else:
                    l=l+1
        return out



            
