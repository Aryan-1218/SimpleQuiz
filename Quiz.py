score = 0

print ("Welcome To Quiz Game \n")

# Q1

print("1) What Is Capital Of India")
print("A)Mumbai")
print("B)Delhi")
print("A)Uttrakhand")
print("A)Tamil Nadu")

Answer = input("Your Answer: ").upper()

if Answer == "B":
    print("Correct\n")
    score += 1

else:
    print("Wrong! Correct Answer Is B) Delhi\n")

#Q2

print ("2) In Which Language This Program Is Written")
print("A)C++")
print("B)HTML")
print("C)Python")
print("D)Java")

Answer = input("Your Answer: ").upper()

if Answer =="C":
    print("Correct\n")
    score += 1

else:
    print("Wrong!,Correct Answer Is C)Python\n") 

#Q3

print("3) Who Is The Father Of India ")
print("A)Jahwarlal Nehru")
print("B)Sardar Vahlabhbhai Patel")
print("C)Mahatma Gandhi")
print("D)Veer savarkar")
Answer = input("Your Answer Is: ").upper()

if Answer == "C":
    print("Correct\n")
    score += 1
else:
    print("Wrong!,Correct Answer Is C)Mahatmah Gandhi")
    

print(f"Your Score Is: {score}/3")
