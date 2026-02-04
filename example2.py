# this program assigns a letter grade 
# based on a numeric score
score = int(input("Enter your score (0-100): "))    
if 90 <= score:
    print("Your grade is A")
elif 80 <= score:
    print("Your grade is B")
elif 70 <= score:
    print("Your grade is C")
elif 60 <= score:
    print("Your grade is D")
else:
    print("Your grade is F")