weight = float(input('enter your weight in kilograms'))
height = 2*float(input('enter your height in meters'))
bmi = weight/height
if bmi <18.5:
    print('you are underweight')
elif 18.5<=bmi<24.9:
    print('your weight is normal')
elif 25<=bmi<29.9:
    print('you are overweight')
else:
    print("obesity")
