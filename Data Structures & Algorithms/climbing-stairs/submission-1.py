class Solution:
    def climbStairs(self, n: int) -> int:

        hashMap={1:1,2:2}
      
        def rec(n):
            if n in hashMap:
                return hashMap[n]
            else:
                value= rec(n-1)+rec(n-2)
                hashMap[n] =value
                return value
                
        return rec(n)