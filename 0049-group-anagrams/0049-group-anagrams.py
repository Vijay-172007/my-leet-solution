class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        dict={}
        for i in strs:
            key="".join(sorted(i))
            if key not in dict:
                dict[key]=[]
            dict[key].append(i)
        return list(dict.values())        