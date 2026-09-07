class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        my_dict = {}
        l = 0
        r = 0
        maxi = 0
        while r < len(s): 
            if s[r] in my_dict: # If character already exists, move left pointer
                l = max(l, my_dict[s[r]] + 1)
            my_dict[s[r]] = r # Store latest index of current character
            maxi = max(maxi, r - l + 1)
            r += 1
        return maxi


if __name__ == "__main__":
    sol = Solution()

    assert sol.lengthOfLongestSubstring("abcabcbb") == 3
    assert sol.lengthOfLongestSubstring("bbbbb") == 1
    assert sol.lengthOfLongestSubstring("pwwkew") == 3
    assert sol.lengthOfLongestSubstring("") == 0
    assert sol.lengthOfLongestSubstring("au") == 2
    print("All test cases passed! ✅")
        