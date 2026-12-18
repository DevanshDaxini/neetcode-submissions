class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:

        n = len(arr)
        for i in range(len(arr)-1):
            x = max(arr[i+1:n])
            arr[i] = x
        
        arr[n-1] = -1

        return arr