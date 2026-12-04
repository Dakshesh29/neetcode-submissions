class Solution:
    def firstUniqChar(self, s: str) -> int:
        nmap = {}
        for i in range(len(s)):
            nmap[s[i]] = nmap.get(s[i],0)+1

        for i in range(len(s)):
            if nmap[s[i]] ==1:
                return i

        return -1