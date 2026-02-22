class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        # init pointer
        pos = 0
        # for each char in s 
        for char in s:
            # find index or position of the character
            pos = t.find(char)
            # if not find it return False
            if pos == -1:
                return False
            # change string for rest of substring to find
            t=t[pos+1:]
        return True

if __name__ == '__main__':
    sol= Solution()
    print(sol.isSubsequence("aaaaaa","bbaaaa"))