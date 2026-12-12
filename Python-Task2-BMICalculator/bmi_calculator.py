print("----- BMI Calculator -----")
weight = float(input("Enter your weight in kilograms: "))
height = float(input("Enter your height in meters: "))
bmi = weight / (height * height)
print(f"\nYour BMI is: {bmi:.2f}")

if bmi < 18.5:
    print("Category: Underweight")
    print("You should try to gain some healthy weight.")
elif bmi >= 18.5 and bmi < 25:
    print("Category: Normal")
    print("Good! Keep it up.")
elif bmi >= 25 and bmi < 30:
    print("Category: Overweight")
    print("Try to do some exercise daily.")
else:
    print("Category: Obese")
    print("PLease consult a doctor and take care of your health.")
