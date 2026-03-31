class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grouped = defaultdict(list)
        for s in strs:
            sortedS = sorted(s)
            sortedS = "".join(sortedS)
            grouped[sortedS].append(s)
        return list(grouped.values())
            
