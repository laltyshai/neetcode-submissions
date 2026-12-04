class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dicts=[]
        groups=defaultdict(list)
        for i in strs:
            a=[0]*26
            for j in i:
                a[ord(j)-ord('a')]+=1
            a=tuple(a)
            groups[a].append(i)
        
        return [i for i in groups.values()]
            
            