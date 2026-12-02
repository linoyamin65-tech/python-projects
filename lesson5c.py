for student in range (1,4):
    marks = int(input(f"Enter marks for student {student}:"))
    if marks >= 70:
        print("Grade A : Excellent work!")
    elif marks >=50:
        print("Grade C : Average pass.")
    elif marks >=40:
        print ("Grade D : Pass.")
    else: 
       print("Grade E")
        
