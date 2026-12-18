class Solution:
    def isPalindrome(self, s: str) -> bool:
       temp= "".join(i for i in s.lower() if i.isalnum())
       res = temp[::-1]
       return temp==res