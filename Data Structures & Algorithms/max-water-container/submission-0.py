class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r = 0,len(heights)-1
        out=0
        while l<r:

            h=min(heights[l],heights[r])
            w=r-l
            area=h*w
            out=max(out,area)

            if heights[l]<heights[r]:
                l=l+1
                
            else:
                r=r-1

           
            
        return out