class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        ans = []

        for i in freq:
            if freq[i] > len(nums) // 3:
                ans.append(i)

        return ans