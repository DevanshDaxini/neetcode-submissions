class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:

        n = len(arr)
        rightMax = -1
        for i in range(n - 1, -1, -1):
            org = arr[i]
            arr[i] = rightMax
            rightMax = max(org, rightMax)
        
        arr[n-1] = -1

        return arr