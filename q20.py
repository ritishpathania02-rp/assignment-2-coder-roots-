l = [10,20,25,30,35,40,50,60,70,80]
a = int(input("enter your number to find"))
if a in l:
    print("your element exists")
else:
    print("your element does not exists")
count = 0
for i in l:
    if i==a:
        count=+1
print(f"your number {a} occured {count} times")
print("======elements in list are =======")
for i in l:
    print(i)
print("even numbers are ")
for i in l :
    if i%2 ==0:
        print(i)