class Solution:
    def isPalindrome(self, s: str) -> bool:
        word = "".join(i for i in s.lower() if i.isalnum())

        l,r=0,len(word)-1

        while l<=r:
            if word[l]==word[r]:
                l+=1
                r-=1
            else:
                return False

        return True
