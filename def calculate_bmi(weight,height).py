def calculate_bmi(weight,height):
    BMI = weight/(height)**2
    NBMI = f"{BMI:.2f}"
    return NBMI
weight = float(input())
height = float(input())

bmi = calculate_bmi(weight, height)
print("Your BMI is:", bmi)