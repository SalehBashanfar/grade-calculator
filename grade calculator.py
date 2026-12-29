def main():
    mark=float(input("enter your mark out of 100? "))
    print(grade_calc(mark))

def grade_calc(student):
    if student>100 or student<0:
        return "please enter a number between 0-100 "
    elif student>=90:
        return "Grade: A"
    elif student>=80:
        return "Grade: B"
    elif student>=70:
        return "Grade: C"
    elif student>=60:
        return "Grade: D"
    else:
        return "Grade: F"

main()