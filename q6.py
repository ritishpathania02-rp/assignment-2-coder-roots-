year1 =int( input('enter your year to check'))
if (year1%4 ==0 and year1%100!=0) or(year1%400 ==0):
    print(f'yes your year =  {year1} is leap year')
else :
    print('not')