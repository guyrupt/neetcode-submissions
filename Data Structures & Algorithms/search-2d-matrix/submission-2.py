class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        l, r = 0, len(matrix)

        while l < r:
            mid = (l + r) // 2
            if matrix[mid][0] > target: 
                r = mid
            else:
                l = mid + 1
        
        if l == 0: return False
        row = matrix[l - 1]

        l, r = 0, len(row)
        while l < r:
            mid = (l + r) // 2
            if row[mid] >= target:
                r = mid
            else:
                l = mid + 1
        
        return l < len(row) and row[l] == target