class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = {}
        def get_key(s:str):
            counts = [0] * 26
            for ch in s:
                counts[ord(ch)-ord('a')] += 1
            return tuple(counts)
        for s in strs:
            key = get_key(s)

            if key in dic:
                dic[key].append(s)
            else:
                dic[key] = [s]

        return list(dic.values())
