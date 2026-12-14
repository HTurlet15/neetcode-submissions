class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        s = 0
        not_eating = 0
        while not_eating < len(students): 
            if students[0] == sandwiches[s]:
                students.pop(0)
                s += 1
                not_eating = 0
            else :
                students.append(students[0])
                students.pop(0)
                not_eating += 1
        return len(students)