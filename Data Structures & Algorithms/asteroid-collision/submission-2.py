class Solution:
    import math
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        """
        [2]
        """
        stack = []
        for a in asteroids:
            asteroid = True
            if not stack:
                stack.append(a)
            elif stack[-1] < 0 and a > 0:
                stack.append(a)
            else:
                while asteroid and stack and (stack[-1] > 0 and a < 0):
                    if abs(stack[-1]) > abs(a):
                        asteroid = False
                    elif abs(stack[-1]) == abs(a):
                        stack.pop()
                        asteroid = False
                    elif abs(stack[-1]) < abs(a):
                        stack.pop()
                if asteroid:
                    stack.append(a)
        return stack


                    
                


                


        