# 学生管理系统 - 演示用（含典型问题）

students = []

def addStudent(name, score):
    students.append({"name": name, "score": score})

def printStudents():
    for s in students:
        print("Name:", s["name"], "Score:", s["score"])

def getAverage():
    total = 0
    for s in students:
        total += s["score"]
    return total / len(students)

def findTopStudent():
    top = students[0]
    for s in students:
        if s["score"] > top["score"]:
            top = s
    return top["name"]

# 测试数据
addStudent("Alice", 88)
addStudent("Bob", 92)
addStudent("Charlie", 75)

printStudents()
print("Average score:", getAverage())
print("Top student:", findTopStudent())

# 问题：如果 students 是空的，getAverage 和 findTopStudent 会崩溃！