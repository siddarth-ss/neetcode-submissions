class Solution:
    def isPalindrome(self, s: str) -> bool:
       temp= "".join(i for i in s.lower() if i.isalnum())
       return temp==temp[::-1]