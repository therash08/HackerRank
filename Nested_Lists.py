if __name__ == '__main__':
    students = []

    for _ in range(int(input())):
        name = input()
        grade = float(input())
        students.append([name, grade])

    # extract all grades
    grades = [g for n, g in students]

    # find the lowest grade
    lowest = min(grades)

    # remove all lowest grades to find second lowest
    second_lowest = min([g for g in grades if g != lowest])

    # find all students who have the second lowest grade
    result = sorted([n for n, g in students if g == second_lowest])

    # print result
    for name in result:
        print(name)
