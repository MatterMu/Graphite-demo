"""
学生管理系统 - 修复版
- 使用 snake_case 命名
- 添加类型提示和文档字符串
- 处理空列表等边界情况
- 避免全局变量副作用（通过函数参数传递）
"""

from typing import List, Dict

def add_student(students: List[Dict[str, float]], name: str, score: float) -> None:
    """向学生列表中添加一名学生。"""
    students.append({"name": name, "score": score})

def print_students(students: List[Dict[str, float]]) -> None:
    """打印所有学生信息。"""
    if not students:
        print("No students to display.")
        return
    for s in students:
        print(f"Name: {s['name']}, Score: {s['score']}")

def get_average(students: List[Dict[str, float]]) -> float:
    """计算学生平均分，若无学生则返回 0.0。"""
    if not students:
        return 0.0
    total = sum(s["score"] for s in students)
    return total / len(students)

def find_top_student(students: List[Dict[str, float]]) -> str:
    """返回分数最高的学生姓名，若无学生则返回 'N/A'。"""
    if not students:
        return "N/A"
    top = max(students, key=lambda x: x["score"])
    return top["name"]

# 主程序入口（避免全局副作用）
if __name__ == "__main__":
    # 初始化学生列表
    student_list: List[Dict[str, float]] = []

    # 添加测试数据
    add_student(student_list, "Alice", 88)
    add_student(student_list, "Bob", 92)
    add_student(student_list, "Charlie", 75)

    # 输出结果
    print_students(student_list)
    print("Average score:", get_average(student_list))
    print("Top student:", find_top_student(student_list))