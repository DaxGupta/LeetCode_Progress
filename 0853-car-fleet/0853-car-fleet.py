class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        cars = sorted(zip(position,speed))
        stack = []

        for p,s in cars:
            time=(target-p)/s

            while stack and time>=stack[-1]:
                stack.pop()
            stack.append(time)
        
        return len(stack)