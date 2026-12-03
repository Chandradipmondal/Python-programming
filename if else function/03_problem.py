name = input("Enter your name:")
eng_mark = int(input("Enter the mark in english:"))
math_mark = int(input("Enter the mark in mathematics:"))
phy_mark = int(input("Enter the mark in Physics:"))
computer_science_mark = int(input("Enter the mark in Computer science:"))
mark = eng_mark +math_mark + phy_mark + computer_science_mark
print(mark)
percentage = (mark/400)*100
print(percentage,"%")
if eng_mark >=40 and math_mark>=40 and phy_mark>=40 and computer_science_mark>=40:
    if percentage<=100 and percentage>=90:
        print("WoW!",name,"score: A+")
    elif percentage>=80:
        print(name, "score: A")
    elif percentage>=70:
        print(name, "score: B")
    elif percentage >=60:
        print(name, "score: C")
    elif percentage >=40:
        print(name, "score: D")
    else:
        print("failed!")
        
else:
    print("Failed")