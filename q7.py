a = int(input('enter the first side of triangle'))
b = int(input('enter the second side of triangle'))
c  = int(input('enter thr third side of triangle'))

if a==b==c:
    print('your triangle is equilateral')
elif a==b or b==c or c==a:
    print('your trianglr is isosceles triangle')
else:
    print('your triangle is right angled triangle')