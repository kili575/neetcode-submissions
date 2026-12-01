class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count = [0] * 26

        if len(s) != len(t):
            return False

        for l in s:
            count[ord(l) - 97] += 1
        for l in t:
            count[ord(l)-97] -= 1
        
        if max(count) != 0 or min(count) != 0:
            return False
        return True