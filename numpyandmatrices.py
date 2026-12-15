def create_3x3_matrix():
    import numpy as np
    return np.array([[40, 75, 60], [80, 50, 75], [90, 85, 87]])


def display_matrix():
    marks = create_3x3_matrix()
    print(marks)

def student_a_marks():
    marks = create_3x3_matrix()
    return marks[0]

def student_b_marks_total():
    marks = create_3x3_matrix()
    return sum(marks[1])

def average_marks_of_each_student():
    marks = create_3x3_matrix()
    return marks.mean(axis=1)

def highest_mark_in_matrix():
    marks = create_3x3_matrix()
    return marks.max()
print("student_a_marks:", student_a_marks())
print("student_b_marks_total:", student_b_marks_total())
print("average_marks_of_each_student:", average_marks_of_each_student())
print("highest_mark_in_matrix:", highest_mark_in_matrix())