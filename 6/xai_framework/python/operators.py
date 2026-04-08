age = 19
has_student_id = True

if age >= 18 and has_student_id:
    print("You are eligible for party with certain discount!")
elif age <=5 :
    print("you have granted a free entry")
elif age< 18:
    print("you have a student discount!")
elif age < 18 and not has_student_id:
    print("you are eligible with full tickit")