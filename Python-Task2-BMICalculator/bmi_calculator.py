
print("----- BMI Calculator -----")

try:
    weight = float(input("Enter your weight in kilograms: "))
    height = float(input("Enter your height in meters: "))

    if weight <= 0 or height <= 0:
        print("Error: Weight and height must be positive numbers.")

    else:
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
            print("Please consult a doctor and take care of your health.")

except ValueError:
    print("Error: Please enter valid numeric values.")
