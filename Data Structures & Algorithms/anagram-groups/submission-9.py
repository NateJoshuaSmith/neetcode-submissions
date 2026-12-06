class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        groups = defaultdict(list)

        for word in strs:
            count = [0] * 26
            for letter in word:
                slot = ord(letter) - ord('a')
                count[slot] += 1
            groups[tuple(count)].append(word)
        return list(groups.values())


        