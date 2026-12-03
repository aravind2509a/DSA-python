class Solution(object):
    def isAnagram( s,t):
        if len(s) != len(t):
            return False
        freq = [0]*26
        for i in range(len(s)):
            freq[ord(s[i]) - ord('a')] +=1

            freq[ord(t[i]) - ord('a')] -=1
        
        return freq == [0]*26


    print(isAnagram("cat","car"))