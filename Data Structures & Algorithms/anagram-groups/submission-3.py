class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}

        for str_ in strs:
            key = "".join(sorted(str_))
            if key in seen:
                seen[key].append(str_)
            else:
                seen[key] = [str_]
        return list(seen.values())
