weight=float(input("Enter the Weight in Kg: "))
height=float(input("Enter the height in M^2"))

bmi=weight/(height**2)

print(f"your BMI IS {bmi}")

if bmi<18.5:
    print("You are Under weight")
elif bmi<24.9:
    print("you are Normal congrats..!")
elif bmi<29.9:
     print("you are over Weight ")
elif bmi>30:
    print("you are obsesed ")     
