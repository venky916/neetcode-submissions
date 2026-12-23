from collections import deque

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        
        studentsHashMap={0:0,1:0}
        sandwichesHashMap={0:0,1:0}
        queue = deque()

        for s in students:
            studentsHashMap[s]+=1
            queue.append(s)
        
        for sa in sandwiches:
            sandwichesHashMap[sa]+=1
        
        if studentsHashMap[0] == sandwichesHashMap[0] and studentsHashMap[1] == sandwichesHashMap[1]:
            return 0

        i=0
        length = len(sandwiches)
        print(queue)
        while i<length:
            if sandwiches[i] == queue[0]:
                queue.popleft()
                studentsHashMap[sandwiches[i]]-=1
                i+=1
            else:
                if studentsHashMap[sandwiches[i]] == 0:
                    break
                else:
                    val = queue.popleft()
                    queue.append(val)
        
        return studentsHashMap[0]+studentsHashMap[1]