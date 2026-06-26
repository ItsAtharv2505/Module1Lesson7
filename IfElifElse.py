weight = float(input("Enter your weight:"))
height = float(input("Enter your height:"))

BMI = weight / (height/100)**2
print("Your BMI is", BMI)

if BMI <= 18.4:
    print("You are underweight")
elif BMI <= 24.9:
    print("You are healthy")
elif BMi <= 29.9:
    print("You are overweight")
else:
    print("You are severely obese")