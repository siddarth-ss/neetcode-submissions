class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        temp = []
        count_s={}
    
        for index,words in enumerate(strs) :
            sort = "".join(sorted(words))
            count_s.setdefault(sort,[]).append(words)

        for vals in count_s.values():
            temp.append(vals)
        return temp




            